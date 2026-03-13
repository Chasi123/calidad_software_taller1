# El código controla el funcionamiento de un semáforo de forma automática.
# En lugar de usar muchas condiciones para saber qué luz prender, el semáforo guarda su estado actual en una clase.
from abc import ABC, abstractmethod


class EstadoSemaforo(ABC):
    @abstractmethod
    def cambiar(self):
        pass


class Rojo(EstadoSemaforo):
    def cambiar(self):
        print("Luz Roja: Los autos se detienen.")
        return Verde()


class Verde(EstadoSemaforo):
    def cambiar(self):
        print("Luz Verde: Los autos avanzan.")
        return Amarillo()


class Amarillo(EstadoSemaforo):
    def cambiar(self):
        print("Luz Amarilla: Precaución, bajando velocidad.")
        return Rojo()


class Semaforo:
    def __init__(self):
        self.estado = Rojo()

    def presionar_boton(self):
        self.estado = self.estado.cambiar()


mi_semaforo = Semaforo()

mi_semaforo.presionar_boton()
mi_semaforo.presionar_boton()
mi_semaforo.presionar_boton()
