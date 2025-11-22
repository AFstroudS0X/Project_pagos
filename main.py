from payment_strategy import CreditCardPayment, PayPalPayment
from payment_processor import PaymentProcessor

print("Sistema de Pagos")

monto = 500

# Pago con tarjeta
tarjeta = CreditCardPayment()
procesador1 = PaymentProcessor(tarjeta)
print(procesador1.process(monto))

# Pago con PayPal
paypal = PayPalPayment()
procesador2 = PaymentProcessor(paypal)
print(procesador2.process(monto))
