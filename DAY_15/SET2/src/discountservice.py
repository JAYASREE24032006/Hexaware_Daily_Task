from functools import reduce


def apply_discounts(fee, discounts):
    return reduce(lambda amount, rule: rule(amount), discounts, fee)
