# simula un sistema de pedidos de un restaurante donde se crean combos de comida de forma automática.
# En lugar de crear cada alimento manualmente, el programa define una "Fábrica de Menús".
# Si eliges la fábrica vegana, el código se asegura de entregarte siempre una hamburguesa de soya y papas de camote;
# si eliges la de carne, te entrega hamburguesa de res y papas normales.
from abc import ABC, abstractmethod

class Hamburguesa(ABC):
    @abstractmethod
    def obtener_nombre(self):
        pass


class Papas(ABC):
    @abstractmethod
    def obtener_tipo(self):
        pass


class HamburguesaRes(Hamburguesa):
    def obtener_nombre(self):
        return "Hamburguesa de Res"


class PapasNormales(Papas):
    def obtener_tipo(self):
        return "Papas con Sal"


class HamburguesaSoya(Hamburguesa):
    def obtener_nombre(self):
        return "Hamburguesa de Soya"


class PapasCamote(Papas):
    def obtener_tipo(self):
        return "Papas de Camote"


class FabricaMenu(ABC):
    @abstractmethod
    def preparar_hamburguesa(self):
        pass

    @abstractmethod
    def preparar_papas(self):
        pass


class MenuCarne(FabricaMenu):
    def preparar_hamburguesa(self):
        return HamburguesaRes()

    def preparar_papas(self):
        return PapasNormales()


class MenuVegano(FabricaMenu):
    def preparar_hamburguesa(self):
        return HamburguesaSoya()

    def preparar_papas(self):
        return PapasCamote()


menu = MenuCarne()
print(f"Hoy como: {menu.preparar_hamburguesa().obtener_nombre()}")
print(f"Acompañado de: {menu.preparar_papas().obtener_tipo()}")
