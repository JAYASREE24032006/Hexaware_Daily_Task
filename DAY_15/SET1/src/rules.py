def and_(*rules):
    return lambda order: all(rule(order) for rule in rules)


def or_(*rules):
    return lambda order: any(rule(order) for rule in rules)


def negate(rule):
    return lambda order: not rule(order)
