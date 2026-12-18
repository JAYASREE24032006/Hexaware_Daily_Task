from functools import partial


def calculate_tax(amount, rate):
    return round(amount * rate / 100, 2)


tn_tax = partial(calculate_tax, rate=5)
kerala_tax = partial(calculate_tax, rate=10)
karnataka_tax = partial(calculate_tax, rate=15)
