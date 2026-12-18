class PaymentError(Exception):
    pass


class ValidationError(PaymentError):
    pass


class ReconciliationError(PaymentError):
    pass


class InvalidAmountError(ValidationError):
    pass
