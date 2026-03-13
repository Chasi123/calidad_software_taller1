# El código simula la preparación de una pizza personalizada de forma ordenada.
# En lugar de intentar crear la pizza de un solo golpe, el programa utiliza un "Constructor" (Builder)
# que permite añadir los elementos uno por uno: primero la masa, luego la salsa y finalmente el ingrediente.
class Pizza:
    def __init__(self):
        self.masa = None
        self.salsa = None
        self.ingrediente = None

    def __str__(self):
        return f"Pizza con masa: {self.masa}, salsa: {self.salsa}  ingrediente: {self.ingrediente}"


class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def build_masa(self, masa):
        self.pizza.masa = masa
        return self

    def build_salsa(self, salsa):
        self.pizza.salsa = salsa
        return self

    def add_ingrediente(self, ingrediente):
        self.pizza.ingrediente = ingrediente
        return self

    def get_pizza(self):
        return self.pizza


builder = PizzaBuilder()
mi_pizza = (
    builder.build_masa("Gruesa")
    .build_salsa("Tomate")
    .add_ingrediente("Pepperoni")
    .get_pizza()
)

print(mi_pizza)
