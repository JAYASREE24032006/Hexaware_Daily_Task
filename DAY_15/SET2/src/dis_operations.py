from src.discount_rule import DiscountRule


def sort_fees(fees, rule):
    return sorted(fees, key=rule.calculate)


def calculate_discounted_fees(fees, rule):
    return list(map(rule.calculate, fees))


def create_discount_rules(names, percentages):
    return list(map(DiscountRule, names, percentages))


def create_dispatch(early_bird, sibling, scholarship):
    return {
        "early_bird": early_bird.calculate,
        "sibling": sibling.calculate,
        "scholarship": scholarship.calculate
    }


def execute_discount(dispatch, choice, fee):
    method = dispatch.get(choice)
    return fee if method is None else method(fee)
