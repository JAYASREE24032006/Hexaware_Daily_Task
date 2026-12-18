def using_comprehension(sales):
    return [
        round(order["revenue"] * (
            0.80 if order["revenue"] >= 3000 else
            0.90 if order["revenue"] >= 2000 else
            0.95 if order["revenue"] >= 1000 else 1
        ), 2)
        for order in sales
    ]


def using_loop(sales):
    result = []
    for order in sales:
        revenue = order["revenue"]
        if revenue >= 3000:
            discount = 0.20
        elif revenue >= 2000:
            discount = 0.10
        elif revenue >= 1000:
            discount = 0.05
        else:
            discount = 0
        result.append(round(revenue * (1 - discount), 2))
    return result
