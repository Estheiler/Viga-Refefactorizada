import numpy as np

def assemble_global_stiffness(elements):
    """
    Recibe lista de elementos (con .stiffness() y .dof_pointer()) 
    y devuelve Kglobal y grados_libertad.
    """
    n_e = len(elements)
    ndof = 2 * (n_e + 1)
    Kglobal = np.zeros((ndof, ndof), dtype=float)
    grados_libertad = np.zeros((n_e, 4), dtype=int)

    for i, e in enumerate(elements):
        k = e.stiffness()
        dofs = e.dof_pointer()
        grados_libertad[i, :] = dofs

        for a in range(4):
            A = dofs[a]
            for b in range(4):
                B = dofs[b]
                Kglobal[A, B] += k[a, b]

    return Kglobal, grados_libertad, ndof
