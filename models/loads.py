# modules/loads.py
import numpy as np

def build_distributed_loads(cfg, grados_libertad):
    """
    Construye el vector global de cargas distribuidas.
    Basado en las listas cfg.cargasDistri y cfg.l.
    """
    l = cfg.l
    cargasDistri = cfg.cargasDistribuida
    Numero_grados_libertad = int(grados_libertad[-1, -1]) + 1
    Fdistribuida = np.zeros(Numero_grados_libertad)

    for carga in cargasDistri:
        tramo = int(carga[0])
        w1 = carga[1]
        w2 = carga[2]

        if w1 < w2:
            r1 = -w1*l[tramo-1]/2 - 3*(w2-w1)*l[tramo-1]/20
            m1 = -w1*l[tramo-1]**2/12 - (w2-w1)*l[tramo-1]**2/30
            r2 = -w1*l[tramo-1]/2 - 7*(w2-w1)*l[tramo-1]/20
            m2 = w1*l[tramo-1]**2/12 + (w2-w1)*l[tramo-1]**2/20
        elif w1 > w2:
            r1 = -w2*l[tramo-1]/2 - 7*(w1-w2)*l[tramo-1]/20
            m1 = -w2*l[tramo-1]**2/12 - (w1-w2)*l[tramo-1]**2/20
            r2 = -w2*l[tramo-1]/2 - 3*(w1-w2)*l[tramo-1]/20
            m2 = w2*l[tramo-1]**2/12 + (w1-w2)*l[tramo-1]**2/30
        else:
            r1 = -w1*l[tramo-1]/2
            m1 = -w1*l[tramo-1]**2/12
            r2 = -w2*l[tramo-1]/2
            m2 = w1*l[tramo-1]**2/12

        gdl1 = int(grados_libertad[tramo-1][0])
        gdl2 = gdl1 + 1
        gdl3 = gdl2 + 1
        gdl4 = gdl3 + 1

        Fdistribuida[gdl1] += r1
        Fdistribuida[gdl2] += m1
        Fdistribuida[gdl3] += r2
        Fdistribuida[gdl4] += m2

    return Fdistribuida


def build_point_loads(cfg, grados_libertad):
    """
    Construye el vector global de cargas puntuales y momentos aplicados.
    Basado en la lista cfg.cargasPuntual.
    """
    Numero_grados_libertad = int(grados_libertad[-1, -1]) + 1
    Fpuntual = np.zeros(Numero_grados_libertad)

    for carga in cfg.cargasPuntual:
        nudo = int(carga[0])
        fuerza = float(-carga[1])
        momento = float(carga[2])

        gdl_f1 = nudo * 2 - 2
        gdl_m1 = gdl_f1 + 1

        Fpuntual[gdl_f1] += fuerza
        Fpuntual[gdl_m1] += momento

    return Fpuntual


def build_total_load(cfg, grados_libertad):
    """
    Crea los tres vectores: Fdistribuida, Fpuntual y F total.
    """
    Fd = build_distributed_loads(cfg, grados_libertad)
    Fp = build_point_loads(cfg, grados_libertad)
    F = Fd + Fp
    return Fd, Fp, F
