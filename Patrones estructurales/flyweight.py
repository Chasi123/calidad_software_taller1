# optimiza el uso de la memoria RAM al evitar crear objetos repetidos que son muy pesados.
# En lugar de guardar toda la información en cada uno de los miles de árboles de un bosque,
# el programa guarda esa información pesada en una "Fábrica" una sola vez.
class ModeloBosque:
    def __init__(self, tipo, color):
        self.tipo = tipo
        self.color = color
        print(f"Cargando texturas pesadas para el árbol: {tipo}")


class FabricaArboles:
    _modelos = {}

    @classmethod
    def obtener_modelo(cls, tipo, color):
        if tipo not in cls._modelos:
            cls._modelos[tipo] = ModeloBosque(tipo, color)
        return cls._modelos[tipo]


class Arbol:
    def __init__(self, x, y, modelo):
        self.x = x
        self.y = y
        self.modelo = modelo

    def dibujar(self):
        print(f"Árbol {self.modelo.tipo} en ({self.x}, {self.y})")


fabrica = FabricaArboles()


pino = fabrica.obtener_modelo("Pino", "Verde")
roble = fabrica.obtener_modelo("Roble", "Café")

bosque = [Arbol(10, 20, pino), Arbol(30, 40, pino), Arbol(50, 60, roble)]

for arbol in bosque:
    arbol.dibujar()
