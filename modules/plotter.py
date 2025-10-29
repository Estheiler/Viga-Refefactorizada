# modules/plotter.py
import numpy as np
import matplotlib.pyplot as plt

def _hide_frame(ax):
    plt.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)
    plt.tick_params(axis='y', which='both', right=False, left=False, labelleft=False)
    for pos in ['right', 'top', 'bottom', 'left']:
        ax.spines[pos].set_visible(False)

def plot_beam_shape_and_loads(coordenadas, apoyos, cargasDistri, xTotal):
    ax = plt.subplot(4, 1, 1)

    h = xTotal[-1] / 20 if xTotal else 1.0
    yTotal_1 = np.linspace(-h, -h, len(xTotal) if xTotal else 2)
    if len(xTotal) > 0:
        ax.fill_between(xTotal, 0, yTotal_1, alpha=0.4, color='red', linewidth=2)
    plt.ylim(-4*h, 8*h)
    _hide_frame(ax)

    # Apoyos
    cont = 0
    for i in range(len(apoyos)):
        nudoApoyo = apoyos[i][0]
        if cont != len(apoyos) - 1:
            x = coordenadas[nudoApoyo-1][0]
        else:
            x = coordenadas[nudoApoyo-1][0] if len(apoyos) == 1 else coordenadas[nudoApoyo-2][1]
        # 0 = apoyo simple (triangulito), 1 = empotramiento (línea)
        if apoyos[i][2] == 0:
            ax.plot(x, -h, linewidth=2, color="black", marker=6, markersize=16)
        elif apoyos[i][2] == 1:
            ax.plot([x, x], [2*h, -3*h], linewidth=5, color="black")
        cont += 1

    # Cargas distribuidas (tramos no a escala, replicando tu idea)
    if len(cargasDistri) > 0:
        valores = []
        for (_, w1, w2) in cargasDistri:
            valores += [w1, w2]
        val_max = max(valores) if valores else 1.0

        for (elem, w1, w2) in cargasDistri:
            e = int(elem)
            x1 = coordenadas[e-1][0]
            x2 = coordenadas[e-1][1]
            y1 = float(w1)/val_max * 6*h
            y2 = float(w2)/val_max * 6*h

            ax.plot([x1, x2], [y1, y2], color='black', linewidth=1)
            ax.plot([x1, x1], [0, y1], color='black', linewidth=1)
            ax.plot([x2, x2], [0, y2], color='black', linewidth=1)
            ax.fill_between([x1, x2], 0, [y1, y2], color='sienna')
            plt.text(x1, y1 + h/2, str(w1))
            plt.text(x2, y2 + h/2, str(w2))


def plot_shear(xTotal, Vtotal, matrizVMtramo, l):
    plt.style.use("seaborn-v0_8-darkgrid")
    ax = plt.subplot(4, 1, 2)
    ax.plot(xTotal, Vtotal, color='blue', linewidth=2)
    ax.plot([xTotal[0], xTotal[-1]], [0, 0], color='black', linewidth=1)
    ax.fill_between(xTotal, 0, Vtotal, alpha=0.3, color='blue')
    plt.ylabel(" Cortante ")
    ax.axes.xaxis.set_ticklabels([])

    # Rótulos en extremos de cada tramo
    for i in range(len(l)):
        x0, x1 = float(matrizVMtramo[i][0]), float(matrizVMtramo[i][1])
        y0, y1 = float(matrizVMtramo[i][2]), float(matrizVMtramo[i][3])
        t0, t1 = str(round(y0, 2)), str(round(y1, 2))

        plt.text(x0, y0 + (0.06 if y0 > 0 else -0.06 if y0 < 0 else 0), t0)
        plt.text(x1, y1 + (0.06 if y1 > 0 else -0.06 if y1 < 0 else 0), t1)


def plot_moment(xTotal, Mtotal, matrizVMtramo, XMmax, Mmax, l):
    ax = plt.subplot(4, 1, 3)
    ax.plot(xTotal, Mtotal, color='red', linewidth=2)
    ax.plot([xTotal[0], xTotal[-1]], [0, 0], color='black', linewidth=1)
    ax.fill_between(xTotal, 0, Mtotal, alpha=0.4, color='red')
    plt.ylabel(" Momento ")
    ax.axes.xaxis.set_ticklabels([])

    # Momentos máximos por cortante cero
    for xcrit, mcrit in zip(XMmax, Mmax):
        if mcrit == 0:
            plt.text(xcrit, mcrit + 0.06, str(round(mcrit, 2)))

    # Rótulos en extremos de tramo (similar a tu lógica)
    for i in range(len(l)):
        x0, x1 = float(matrizVMtramo[i][0]), float(matrizVMtramo[i][1])
        m0, m1 = float(matrizVMtramo[i][4]), float(matrizVMtramo[i][5])
        t0, t1 = str(round(m0, 2)), str(round(m1, 2))
        plt.text(x0, m0 + 0.06, t0)
        plt.text(x1, m1 + 0.06, t1)


def plot_deflection(xTotal, Dtotal, matrizVMtramo, l):
    plt.style.use("seaborn-v0_8-darkgrid")
    ax = plt.subplot(4, 1, 4)
    ax.plot(xTotal, Dtotal, color='green', linewidth=2, linestyle="--")
    ax.plot([xTotal[0], xTotal[-1]], [0, 0], color='black', linewidth=1)
    ax.fill_between(xTotal, 0, Dtotal, alpha=0.3, color='green')
    plt.xlabel("Longitud de la Viga")
    plt.ylabel(" Deflexión ")

    for i in range(len(l)):
        x0, x1 = float(matrizVMtramo[i][0]), float(matrizVMtramo[i][1])
        d0, d1 = float(matrizVMtramo[i][6]), float(matrizVMtramo[i][7])
        t0, t1 = str(round(d0, 2)), str(round(d1, 2))
        plt.text(x0, d0 + (0.06 if d0 > 0 else -0.06 if d0 < 0 else 0), t0)
        plt.text(x1, d1 + (0.06 if d1 > 0 else -0.06 if d1 < 0 else 0), t1)


def plot_all(coordenadas, apoyos, cargasDistri, xTotal, Vtotal, Mtotal, Dtotal, matrizVMtramo, XMmax, Mmax, l):
    # 1) Forma de viga + apoyos + cargas
    plot_beam_shape_and_loads(coordenadas, apoyos, cargasDistri, xTotal)
    # 2) Cortante
    plot_shear(xTotal, Vtotal, matrizVMtramo, l)
    # 3) Momento
    plot_moment(xTotal, Mtotal, matrizVMtramo, XMmax, Mmax, l)
    # 4) Deflexión
    plot_deflection(xTotal, Dtotal, matrizVMtramo, l)
    plt.show()
