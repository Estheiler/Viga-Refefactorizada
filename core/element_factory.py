from typing import List
from models.beam_element import BeamElement

class ElementFactory:
    @staticmethod
    def create_beam_elements(E: List[float], I: List[float], L: List[float]):
        """
        Devuelve una lista de BeamElement, uno por tramo.
        E, I, L: listas por tramo.
        """
        n = len(L)
        assert len(E) == len(I) == n, "E, I y L deben tener la misma longitud"
        elements = []
        for i in range(n):
            elem = BeamElement(E[i], I[i], L[i], index=i)
            elements.append(elem)
        return elements
