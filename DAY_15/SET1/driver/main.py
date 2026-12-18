from src.order import Order
from src.validation import (
    validate_amount, validate_pin, stock_validation,
    valid_coupon, valid_payment
)
from src.rules import and_, or_, negate
from src.orderservice import (
    get_amounts, total_payable, highest_order_value,
    find_orders_by_orderid
)
from src.taxes import tn_tax, kerala_tax, karnataka_tax


def main():
    orders = [
        Order(101, 1500, "600001", 5, False, "UPI"),
        Order(102, -500, "600002", 3, False, "Card"),
        Order(103, 2000, "123", 4, False, "COD"),
        Order(104, 3000, "600004", 0, False, "UPI"),
        Order(105, 1200, "600005", 2, True, "Card"),
        Order(106, 1800, "600006", 5, False, "Cheque"),
        Order(107, 2500, "600007", 8, False, "UPI"),
        Order(108, 4000, "600008", 6, False, "Card"),
        Order(109, 0, "600009", 0, True, "Cheque"),
        Order(110, 5000, "600010", 9, False, "COD")
    ]
    rules = [validate_amount, validate_pin, stock_validation,
             valid_coupon, valid_payment]
    labels = ["Amount", "Pincode", "Stock", "Coupon", "Payment"]
    print("SET 1 - ORDER VALIDATION AND PROCESSING")
    print(f"ORDER {orders[0].order_id} VALIDATION")
    for label, rule in zip(labels, rules):
        print(f"{label:<8}: {rule(orders[0])}")

    all_rules = and_(*rules)
    valid = list(filter(all_rules, orders))
    either = filter(or_(validate_amount, stock_validation), orders)
    invalid = filter(negate(all_rules), orders)
    no_stock = filter(negate(stock_validation), orders)

    print("\nVALID ORDERS")
    for order in valid:
        print(f"{order.order_id}: {order.amount:,.2f}")
    print("Valid amount OR stock:", [o.order_id for o in either])
    print("Invalid orders:", [o.order_id for o in invalid])
    print("Out of stock:", [o.order_id for o in no_stock])

    print("\nMAP AND REDUCE")
    total = total_payable(valid)
    print("Order amounts:", get_amounts(valid))
    print(f"Total payable: {total:,.2f}")
    print(f"Highest value: {highest_order_value(valid):,.2f}")

    print("\nSAMPLE TAX CALCULATION")
    for name, tax in [("TN", tn_tax), ("KL", kerala_tax),
                      ("KA", karnataka_tax)]:
        print(f"{name}: {tax(total):,.2f}")

    print("\nORDER LOOKUP")
    try:
        search_id = int(input("Enter Order ID: "))
    except (ValueError, EOFError):
        print("Invalid order ID")
        return
    if (order := find_orders_by_orderid(orders, search_id)) is None:
        print("Order not found")
    else:
        print("Order found")
        print("Order ID:", order.order_id)
        print("Amount:", order.amount)
        print("Pincode:", order.pincode)
        print("Stock:", order.stock)
        print("Payment:", order.payment_mode)


if __name__ == "__main__":
    main()
