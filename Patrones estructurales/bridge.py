# separa la forma del objeto de su color para que puedan variar de manera independiente.
from abc import ABC, abstractmethod

class Color(ABC):
    @abstractmethod
    def aplicar(self): pass

class Rojo(Color):
    def aplicar(self): return "Pintado de Rojo"

class Azul(Color):
    def aplicar(self): return "Pintado de Azul"

class Forma(ABC):
    def __init__(self, color):
        self.color = color  
    
    @abstractmethod
    def dibujar(self): pass

class Circulo(Forma):
    def dibujar(self):
        return f"Círculo {self.color.aplicar()}"

class Cuadrado(Forma):
    def dibujar(self):
        return f"Cuadrado {self.color.aplicar()}"

circulo_rojo = Circulo(Rojo())
cuadrado_azul = Cuadrado(Azul())

print(circulo_rojo.dibujar())
print(cuadrado_azul.dibujar())