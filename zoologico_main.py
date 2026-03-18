from animal import Animal
from inventario import Alimento

class Mamifero(Animal):
    def __init__(self, identificador, especie, peso, meses_gestacion):
        super().__init__(identificador, especie, peso)
        self._meses_gestacion = meses_gestacion

    def calcular_racion(self):
        return self._peso * 0.08


class Reptil(Animal):
    def __init__(self, identificador, especie, peso, es_venenoso):
        super().__init__(identificador, especie, peso)
        self._es_venenoso = es_venenoso

    def calcular_racion(self):
        return self._peso * 0.05


leon = Mamifero("M001", "León", 190)
cobra = Reptil("R001", "Cobra", 6)
carne = Alimento("AL-01", "Carne", 50)

elementos = [leon, cobra, carne]

for e in elementos:
    if hasattr(e, "calcular_racion"):
        print(e.calcular_racion())
    if hasattr(e, "gestionar_uso"):
        print(e.gestionar_uso())