# Clase que usa INYECCIÓN DE DEPENDENCIAS
# Recibe la estrategia desde afuera: NO la crea internamente (SOLID: D)

class PaymentProcessor:

    def __init__(self, payment_method):
        self.payment_method = payment_method  # Inyeccion de dependencia

    def process(self, amount):
        return self.payment_method.pay(amount)
