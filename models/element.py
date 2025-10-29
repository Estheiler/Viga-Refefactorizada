import numpy as np

class Element:
    """Base para elementos de viga 2D con 2 nodos y 2 GDL/nodo: [v1, θ1, v2, θ2]."""
    def __init__(self, E: float, I: float, L: float, index: int):
        self.E = float(E)
        self.I = float(I)
        self.L = float(L)
        self.index = index  # 0-based (elemento i)

    def dof_pointer(self):
        """
        Retorna los 4 GDL globales de este elemento (0-based), 
        """
        base = self.index * 2
        return np.array([base, base + 1, base + 2, base + 3], dtype=int)

    def stiffness(self) -> np.ndarray:
        """Implementar en la clase concreta."""
        raise NotImplementedError
