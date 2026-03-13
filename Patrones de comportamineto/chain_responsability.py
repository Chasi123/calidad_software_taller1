# El código organiza una línea de aprobación para gastos de dinero.
# Funciona como una cadena donde cada persona tiene un límite de autoridad: el asistente solo aprueba hasta $100,
#  el jefe hasta $500 y el director hasta $1000. Cuando llega una solicitud, se entrega al primero de la fila;
# si él no tiene permiso para aprobar esa cantidad, pasa la responsabilidad al siguiente de forma automática.
class Manejador:
    def __init__(self, siguiente=None):
        self.siguiente = siguiente

    def set_siguiente(self, siguiente):
        self.siguiente = siguiente
        return siguiente

    def procesar(self, monto):
        if self.siguiente:
            return self.siguiente.procesar(monto)
        return "Gasto rechazado: Monto demasiado alto."


class Asistente(Manejador):
    def procesar(self, monto):
        if monto <= 100:
            return f"Asistente: Aprobado gasto de ${monto}."
        return super().procesar(monto)


class Jefe(Manejador):
    def procesar(self, monto):
        if monto <= 500:
            return f"Jefe: Aprobado gasto de ${monto}."
        return super().procesar(monto)


class Director(Manejador):
    def procesar(self, monto):
        if monto <= 1000:
            return f"Director: Aprobado gasto de ${monto}."
        return super().procesar(monto)


asistente = Asistente()
jefe = Jefe()
director = Director()


asistente.set_siguiente(jefe).set_siguiente(director)

print(asistente.procesar(50))
print(asistente.procesar(350))
print(asistente.procesar(800))
print(asistente.procesar(5000))
