
class Config:
    """
    Clase Singleton para almacenar la configuración global
    del análisis estructural de vigas por elementos finitos.
    """

    _instance = None

    def __new__(cls):
        """Garantiza que solo exista una instancia única."""
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)

            # Parámetros iniciales por defecto
            cls._instance.E = [2000, 2000]
            cls._instance.I = [0.0251, 0.025]
            cls._instance.l = [6, 3]

            cls._instance.cargasDistribuida = [
                [1, 1500, 1500]
            ]
            cls._instance.cargasPuntual = []
            cls._instance.apoyos = [
                [1, 1, 0], [3, 1, 0]
            ]
        return cls._instance

    # -------- utilidades ----------
    @property
    def num_elements(self) -> int:
        return len(self.l)

    @property
    def num_nodes(self) -> int:
        return self.num_elements + 1
    
    def show_config(self):
        """Muestra la configuración actual."""
        print("\n ENTRADA DEL ANÁLISIS")
        print(f"Tramos (n): {self.num_elements()}  |  Nudos: {self.num_nodes()}")
        print(f"E: {self.E}")
        print(f"I: {self.I}")
        print(f"l: {self.l}")
        print(f"cargas Distribuidas: {self.cargasDistribuida}")
        print(f"cargas Puntuales: {self.cargasPuntual}")
        print(f"apoyos: {self.apoyos}")
        print("────────────────────────────────────────────")

    def update(self, **kwargs):
        """Permite actualizar valores de configuración dinámicamente."""
        allowed = {"E", "I", "l", "cargasDistribuida", "cargasPuntual", "apoyos"}
        for k, v in kwargs.items():
            if k not in allowed:
                print(f"Advertencia: '{k}' no es un parámetro válido.")
                continue
            setattr(self, k, v)
