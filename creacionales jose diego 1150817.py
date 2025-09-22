# ----- Interfaz unificada -----
class PaymentProcessor:
    def pay(self, amount: float):
        raise NotImplementedError("Debe implementarse en el adaptador")


# ----- APIs externas simuladas -----
class CreditCardPayment:
    def charge(self, card_number, amount):
        return f"Cobrando {amount} USD a la tarjeta {card_number}"


class PayPalPayment:
    def send_payment(self, email, amount):
        return f"Enviando {amount} USD desde cuenta PayPal {email}"


class CryptoPayment:
    def transfer(self, wallet_address, amount):
        return f"Transfiriendo {amount} USD en criptomonedas a {wallet_address}"


# ----- Adaptadores -----
class CreditCardAdapter(PaymentProcessor):
    def __init__(self, card_number):
        self.card_number = card_number
        self.cc_payment = CreditCardPayment()

    def pay(self, amount: float):
        return self.cc_payment.charge(self.card_number, amount)


class PayPalAdapter(PaymentProcessor):
    def __init__(self, email):
        self.email = email
        self.paypal_payment = PayPalPayment()

    def pay(self, amount: float):
        return self.paypal_payment.send_payment(self.email, amount)


class CryptoAdapter(PaymentProcessor):
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address
        self.crypto_payment = CryptoPayment()

    def pay(self, amount: float):
        return self.crypto_payment.transfer(self.wallet_address, amount)


# ----- Uso en la aplicación -----
def process_payment(processor: PaymentProcessor, amount: float):
    print(processor.pay(amount))


if __name__ == "__main__":
    cc = CreditCardAdapter("4111-1111-1111-1111")
    paypal = PayPalAdapter("user@example.com")
    crypto = CryptoAdapter("0xABCDEF123456")

    process_payment(cc, 100.0)
    process_payment(paypal, 200.0)
    process_payment(crypto, 300.0)