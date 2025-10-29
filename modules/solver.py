import numpy as np

def get_restrained_dofs(cfg):
    """
    Devuelve una lista con los grados de libertad restringidos,
    basados en los apoyos del Singleton cfg.
    """
    apoyos = cfg.apoyos
    gdl_restringidos = []

    for apoyo in apoyos:
        nudo = int(apoyo[0])
        rest_vert = int(apoyo[1])
        rest_giro = int(apoyo[2])

        if rest_vert == 1:
            gdl_restringidos.append((nudo * 2 - 1) - 1)
        if rest_giro == 1:
            gdl_restringidos.append((nudo * 2) - 1)

    return gdl_restringidos


def solve_displacements(Kglobal, F, gdl_restringidos):
    """
    Aplica condiciones de contorno y resuelve desplazamientos.
    Retorna el vector completo U y el vector reducido Ured.
    """
    # Copias para reducción
    Kcopy = Kglobal.copy()
    Fcopy = F.copy()

    # Eliminamos filas y columnas restringidas
    Kcopy = np.delete(Kcopy, gdl_restringidos, axis=0)
    Kcopy = np.delete(Kcopy, gdl_restringidos, axis=1)
    Fcopy = np.delete(Fcopy, gdl_restringidos, axis=0)

    # Resolver sistema reducido
    Ured = np.linalg.solve(Kcopy, Fcopy)

    # Reconstruir vector completo U
    ndof = len(F)
    U = np.zeros(ndof)
    libres = [i for i in range(ndof) if i not in gdl_restringidos]

    for i, dof in enumerate(libres):
        U[dof] = Ured[i]

    return U, Ured


def compute_reactions(Kglobal, F, U):
    """
    Calcula las reacciones de apoyo: R = K*U - F.
    """
    Reacciones = np.dot(Kglobal, U) - F
    Reacciones = np.round(Reacciones, 5)
    return Reacciones


def run_solver(cfg, Kglobal, F):
    """
    Función principal del módulo solver.
    Aplica CC, resuelve U y calcula Reacciones.
    """
    # Determinar grados restringidos
    gdl_restringidos = get_restrained_dofs(cfg)

    # Resolver desplazamientos
    U, Ured = solve_displacements(Kglobal, F, gdl_restringidos)

    # Calcular reacciones
    Reacciones = compute_reactions(Kglobal, F, U)

    return U, Ured, Reacciones, gdl_restringidos