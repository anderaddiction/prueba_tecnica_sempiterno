from abc import ABC, abstractmethod

class Envio(ABC):
    def __init__(self, peso_kg: float, distancia_km: float):
        self.peso_kg = peso_kg
        self.distancia_km = distancia_km

    @abstractmethod
    def calcular_costo(self) -> float:
        pass

class EnvioTerrestre(Envio):
    def calcular_costo(self) -> float:
        return (self.distancia_km * 0.50) + (self.peso_kg * 2.00)

class EnvioAereo(Envio):
    def calcular_costo(self) -> float:
        return (self.distancia_km * 1.20) + (self.peso_kg * 5.00)

def procesar_envios(lista_de_envios: list[Envio]) -> list[float]:
    costos = []
    for envio in lista_de_envios:
        costos.append(envio.calcular_costo())
    return costos

envios_a_procesar = [
    EnvioTerrestre(peso_kg=10, distancia_km=50),
    EnvioAereo(peso_kg=5, distancia_km=100),
    EnvioTerrestre(peso_kg=25, distancia_km=10),
]

costos_calculados = procesar_envios(envios_a_procesar)
print(costos_calculados)