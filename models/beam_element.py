import numpy as np
from models.element import Element

class BeamElement(Element):
    """Elemento de viga Euler-Bernoulli (rigidez 4x4)"""
    def stiffness(self) -> np.ndarray:
        E, I, L = self.E, self.I, self.L
        a = 12 * E * I / L**3
        b = 6  * E * I / L**2
        c = 4  * E * I / L
        d = 2  * E * I / L
        return np.array([
            [ a,  b, -a,  b],
            [ b,  c, -b,  d],
            [-a, -b,  a, -b],
            [ b,  d, -b,  c]
        ], dtype=float)