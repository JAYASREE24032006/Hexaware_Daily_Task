from functools import reduce
from src.order import Order


def get_amounts(orders):
    return list(map(lambda order: order.amount, orders))


def total_payable(orders):
    return reduce(lambda a, b: a + b, get_amounts(orders), 0)


def highest_order_value(orders):
    amounts = get_amounts(orders)
    return reduce(max, amounts) if amounts else 0


def find_orders_by_orderid(orders: list[Order],
                           order_id: int) -> Order | None:
    return next((o for o in orders if o.order_id == order_id), None)
