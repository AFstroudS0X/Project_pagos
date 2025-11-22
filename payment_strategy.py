from abc import ABC, abstractmethod

# INTERFAZ/Se aplica patron de diseño strategy
class PaymentStrategy(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# estrategia concreta: pago con tarjeta
class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Pagado ${amount} con tarjeta de credito."


# estrategia concreta: pago con PayPal
class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Pagado ${amount} usando PayPal."
