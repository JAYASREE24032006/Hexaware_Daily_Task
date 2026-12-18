validate_amount = lambda order: order.amount > 0

validate_pin = lambda order: (
    len(str(order.pincode)) == 6
    and str(order.pincode).isdigit()
    and str(order.pincode).startswith("6")
)

stock_validation = lambda order: order.stock > 0
valid_coupon = lambda order: not order.coupon_expired
valid_payment = lambda order: order.payment_mode in ("UPI", "Card", "COD")
