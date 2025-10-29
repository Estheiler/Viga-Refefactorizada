# modules/postprocess.py
import numpy as np
import math

def compute_coordinates(l):
    """
    Coordenadas acumuladas por tramo:
    matriz (n_tramos x 2) con [x_ini, x_fin] de cada tramo.
    """
    coords = np.zeros((len(l), 2))
    if len(l) == 0:
        return coords
    coords[0][1] = l[0]
    for i in range(1, len(l)):
        coords[i][0] = coords[i-1][1]
        coords[i][1] = coords[i][0] + l[i]
    return coords


def complete_distributed_loads(cfg, n_tramos):
    """
    Devuelve una matriz (n_tramos x 2) con w1, w2 por tramo.
    Si el tramo no está en cfg.cargasDistri queda [0, 0].
    """
    cargasDistriAll = np.zeros((n_tramos, 2))
    for elem, w1, w2 in cfg.cargasDistribuida:
        idx = int(elem) - 1
        if 0 <= idx < n_tramos:
            cargasDistriAll[idx, 0] = float(w1)
            cargasDistriAll[idx, 1] = float(w2)
    return cargasDistriAll


def compute_section_constants(E, I, l, grados_libertad, U, cargasDistriAll, coords):
    """
    Calcula A, B, C1..C4 por tramo (idéntico a tu lógica original).
    Retorna matriz (n_tramos x 6): [A, B, C1, C2, C3, C4]
    """
    n = len(l)
    consts = np.zeros((n, 6))
    for i in range(n):
        x1 = round(coords[i][0], 5)
        x2 = round(coords[i][1], 5)
        w1 = round(cargasDistriAll[i][0], 5)
        w2 = round(cargasDistriAll[i][1], 5)
        EI = float(E[i] * I[i])

        u1 = round(U[int(grados_libertad[i][0])], 5)
        u2 = round(U[int(grados_libertad[i][1])], 5)
        u3 = round(U[int(grados_libertad[i][2])], 5)
        u4 = round(U[int(grados_libertad[i][3])], 5)

        A = (w2 - w1) / (x2 - x1) if (x2 - x1) != 0 else 0.0
        B = w1 - A * x1

        matrizXX = [
            [x1**3/6, x1**2/2, x1, 1],
            [x1**2/2, x1, 1, 0],
            [x2**3/6, x2**2/2, x2, 1],
            [x2**2/2, x2, 1, 0],
        ]
        matrizAB = [
            EI*u1 + A*x1**5/120 + B*x1**4/24,
            EI*u2 + A*x1**4/24  + B*x1**3/6,
            EI*u3 + A*x2**5/120 + B*x2**4/24,
            EI*u4 + A*x2**4/24  + B*x2**3/6,
        ]
        matrizCS = np.dot(np.linalg.inv(np.array(matrizXX, dtype=float)),
                          np.array(matrizAB, dtype=float))

        consts[i, 0] = round(A, 5)
        consts[i, 1] = round(B, 5)
        consts[i, 2] = round(matrizCS[0], 5)
        consts[i, 3] = round(matrizCS[1], 5)
        consts[i, 4] = round(matrizCS[2], 5)
        consts[i, 5] = round(matrizCS[3], 5)
    return consts


def build_diagrams(l, coords, consts, cfg):
    """
    Genera los vectores globales xTotal, Vtotal, Mtotal, Dtotal,
    la matriz resumen por tramo 'matrizVMtramo',
    y localiza momentos máximos (XMmax, Mmax) replicando tu lógica.
    """
    Vtotal, Mtotal, Dtotal, xTotal = [], [], [], []
    Mmax, XMmax = [], []
    TramoCargasUniforme = []

    # detectar tramos con carga uniforme (w1 == w2)
    for (elem, w1, w2) in cfg.cargasDistribuida:
        if float(w1) == float(w2):
            TramoCargasUniforme.append(int(elem))

    matrizVMtramo = np.zeros((len(l), 8))
    for i in range(len(l)):
        x1, x2 = coords[i][0], coords[i][1]
        A, B, c1, c2, c3, c4 = consts[i]

        xTramo = np.linspace(x1, x2, 21)
        Vtramo = -A*xTramo**2/2 - B*xTramo + c1
        Mtramo = -A*xTramo**3/6 - B*xTramo**2/2 + c1*xTramo + c2
        Dtramo = -A*xTramo**5/120 - B*xTramo**4/24 + c1*xTramo**3/6 + c2*xTramo**2/2 + c3*xTramo + c4

        # momento máximo por cortante cero (si A != 0)
        if A != 0:
            disc = abs((2*A*c1 - 2*A*0 + B**2)/A**2)
            xC1 = math.sqrt(disc) + (-B/A)
            xC2 = -math.sqrt(disc) + (-B/A)
            xCrit = xC1 if xC1 > xC2 else xC2
            momentoMaximo = -A*xCrit**3/6 - B*xCrit**2/2 + c1*xCrit + c2
            XMmax.append(xCrit); Mmax.append(momentoMaximo)

        # Si es carga uniforme, momento máximo al centro del tramo
        for j in TramoCargasUniforme:
            if i == j - 1:
                xCenter = (l[i]/2.0) + coords[i][0]
                momentoMaximo = -A*xCenter**3/6 - B*xCenter**2/2 + c1*xCenter + c2
                XMmax.append(xCenter); Mmax.append(momentoMaximo)

        # guardar extremos del tramo
        matrizVMtramo[i, 0] = x1
        matrizVMtramo[i, 1] = x2
        matrizVMtramo[i, 2] = Vtramo[0]
        matrizVMtramo[i, 3] = Vtramo[-1]
        matrizVMtramo[i, 4] = Mtramo[0]
        matrizVMtramo[i, 5] = Mtramo[-1]
        matrizVMtramo[i, 6] = Dtramo[0]
        matrizVMtramo[i, 7] = Dtramo[-1]

        xTotal.extend(xTramo.tolist())
        Vtotal.extend(Vtramo.tolist())
        Mtotal.extend(Mtramo.tolist())
        Dtotal.extend(Dtramo.tolist())

    return {
        "xTotal": xTotal,
        "Vtotal": Vtotal,
        "Mtotal": Mtotal,
        "Dtotal": Dtotal,
        "matrizVMtramo": matrizVMtramo,
        "Mmax": Mmax,
        "XMmax": XMmax,
        "TramoCargasUniforme": TramoCargasUniforme
    }