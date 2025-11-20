# prueba_tecnica_sempiterno
Prueba Técnica Python - Nivel Semi-Senior
A continuación, se presentan preguntas teóricas, ejercicios de programación y preguntas de diseño. Se recomienda dedicar un tiempo para responder cada sección.
I. Preguntas Teóricas y Conceptuales (Valor: 40%)
Responde de forma clara y concisa a las siguientes preguntas, idealmente incluyendo ejemplos de código donde sea pertinente.
1. Generadores vs. Estructuras de Datos
Explica la principal diferencia entre un Generador (creado con yield) y una estructura de datos completa como una Lista o una Tupla en términos de uso de memoria y rendimiento. Proporciona un caso de uso específico (un ejemplo del mundo real) donde un generador sea la solución significativamente superior.
Respuesta:
	El generador actua como un lazy load puede generar lineas de codigo sin guardar ni una sola en memoria, mientras que las tuplas se almacenan en momoria a medida se iteran.
	Una caso de usao de un generador yield puede ser la importacion/exportacion de un documento csv. Este puede mostrar todo el documento sin guardar nada en memoria.
2. Decoradores y su Ámbito (Scope)
Un Decorador es un patrón de diseño fundamental en Python.
    1. Explica en una frase qué problema principal resuelve un decorador.
Respuesta: El decorador permite que un objeto a una función se extienda su funcionalidad sin modificar el codigo fuente
    2. Describe cómo se relaciona el concepto de cierre (closure) con el funcionamiento interno de un decorador.
Respuesta: Un cierre porque mantiene y accede a variables del ámbito donde fue definido
    3. ¿Cómo harías para que un decorador acepte argumentos? Muestra la estructura de las funciones anidadas que se necesitarían.
Respuesta:
def decorador_con_args(arg1, arg2):
    def wrapper(func):
        print(f"Argumentos: {arg1}, {arg2}")
        return func
    return wrapper

3. Context Managers y la Declaración with
¿Para qué se utiliza la declaración with y qué problema de manejo de recursos ayuda a prevenir?
Respuesta: Se utiliza para hacer mejor uso de recursos en conexiones. Y ayuda a prevenir que los recurso se liberen o o cierren antes de la jecucion de un codigo.

4. Concurrencia y Paralelismo
Describe la diferencia conceptual entre Multithreading y Asyncio (async/await) en Python, y en qué tipo de escenarios es preferible utilizar uno sobre el otro. Menciona la restricción clave de Python (el GIL) que afecta al Multithreading.
Respuesta:
	 El multithreading es cuando varios hilos trabajan para ejecutar un proceso sin hacer que la memoria colapse, mientras que el asyncio es cuando un hilo puede ejecutar varios procesos a travez de un ciclo. El GIL permite que un solo hilo de Python ejecute código bytecode en un momento indicado
5. El Operador super()
Cuando se trabaja con herencia múltiple, el operador super() es crucial. Explica el papel del MRO (Method Resolution Order) en cómo super() determina a qué clase llamar, especialmente en un diamante de herencia (clase A -> B y C -> D, donde D hereda de B y C).
II. Ejercicios de Programación (Valor: 40%)
Resuelve los siguientes ejercicios utilizando código Python limpio y eficiente.
Ejercicio 1: Filtrado y Transformación con List Comprehension
Dada una lista de diccionarios, escribe una única expresión de list comprehension que realice el siguiente proceso:
    1. Filtra solo a los usuarios que tengan is_active igual a True y cuya score sea mayor o igual a 85.
    2. Transforma la lista filtrada para que solo contenga los valores del campo 'username' de esos usuarios.
data = [ {'username': 'alice_dev', 'score': 92, 'is_active': True}, {'username': 'bob_qa', 'score': 78, 'is_active': False}, {'username': 'charlie_pm', 'score': 85, 'is_active': True}, {'username': 'david_analyst', 'score': 95, 'is_active': False}, {'username': 'eve_eng', 'score': 88, 'is_active': True}, ] # Escribe tu solución aquí:# usernames_filtrados = …

Respuesta:
data = [
    {'username': 'alice_dev', 'score': 92, 'is_active': True},
    {'username': 'bob_qa', 'score': 78, 'is_active': False},
    {'username': 'charlie_pm', 'score': 85, 'is_active': True},
    {'username': 'david_analyst', 'score': 95, 'is_active': False},
    {'username': 'eve_eng', 'score': 88, 'is_active': True},
]



usernames_filtrados = [
	user['username']
	for user in data
	if user['is_active'] and user['score'] >= 85
]


III. Diseño, Arquitectura y Calidad (Valor: 20%)
1. Diseño de Clases (POO) y Abstracción
Diseña una jerarquía de clases para un Sistema de Procesamiento de Logística.
    1. Define una clase base abstracta llamada Envio con un método abstracto calcular_costo().
    2. Define al menos dos subclases concretas (ej: EnvioTerrestre, EnvioAereo).
    3. Asegúrate de que cada subclase implemente calcular_costo() de manera diferente.
    4. Escribe una función de alto nivel, procesar_envios(lista_de_envios), que reciba una lista de objetos Envio y llame al método calcular_costo() de cada uno, demostrando Polimorfismo.

Respuesta:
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
        costo_fijo_km = 0.50
        costo_por_kg = 2.00
        return (self.distancia_km * costo_fijo_km) + (self.peso_kg * costo_por_kg)

class EnvioAereo(Envio):
    def __init__(self, peso_kg: float, distancia_km: float, tiene_seguro: bool):
        super().__init__(peso_kg, distancia_km)
        self.tiene_seguro = tiene_seguro

    def calcular_costo(self) -> float:
        costo_base_aereo = 1.20
        costo_sin_seguro = (self.distancia_km * costo_base_aereo) + (self.peso_kg * 5.00)

        if self.tiene_seguro:
            return costo_sin_seguro * 1.15 
        return costo_sin_seguro

def procesar_envios(lista_de_envios: list[Envio]) -> list[float]:
    costos = []
    for envio in lista_de_envios:
        costo = envio.calcular_costo()
        costos.append(costo)
    return costos

envios = [
    EnvioTerrestre(peso_kg=10, distancia_km=50),
    EnvioAereo(peso_kg=5, distancia_km=100, tiene_seguro=True),
    EnvioTerrestre(peso_kg=25, distancia_km=10),
]

2. Pruebas Unitarias y Mocking
Estás escribiendo un servicio Python que interactúa con una API de terceros (ej: un servicio de pago o clima).
    1. Explica por qué es fundamental usar mocking para probar unitariamente una función que depende de esta API externa.
    2. Usando la librería unittest.mock (o pytest-mock si lo prefieres), describe o muestra cómo simularías la respuesta (ej: un código HTTP 200 con un JSON específico) de la llamada a la API de terceros para que tu prueba unitaria se ejecute de manera aislada y rápida.
Respuesta:
import unittest
from unittest.mock import patch

class TestServicio(unittest.TestCase):

    @patch('mi_servicio.requests.get')
    def test_obtener_clima_exitoso(self, mock_get):
        mock_response = mock_get.return_value 
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "ciudad": "Madrid",
            "temp": 25,
            "condicion": "Soleado"
        }

        resultado = mi_servicio.get_datos_clima("Madrid")
        self.assertEqual(resultado['temp'], 25)
        mock_get.assert_called_once()

