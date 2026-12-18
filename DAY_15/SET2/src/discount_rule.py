class DiscountRule:
    def __init__(self, name, percentage):
        if not 0 <= percentage <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self.name = name
        self.percentage = percentage

    def calculate(self, fee):
        return round(fee * (1 - self.percentage / 100), 2)

    def __call__(self, fee):
        return self.calculate(fee)
