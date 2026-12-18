from math import isfinite

discount_state = {"applied_discounts": []}

class DiscountError(ValueError):
    pass

def is_number(value):
    return (
        type(value) in (int, float) and isfinite(value)
    )

def calculate_final_price(price, coupon_discount=0,
                          loyalty_discount=0):
    if not is_number(price):
        raise DiscountError("Price must be a valid number.")
    if price <= 0:
        raise DiscountError("Price must be greater than zero.")

    discounts = [
        ("coupon", coupon_discount),
        ("loyalty", loyalty_discount)
    ]
    for name, discount in discounts:
        if not is_number(discount):
            raise DiscountError("Discount must be a valid number.")
        if not 0 <= discount <= 100:
            raise DiscountError("Discount must be between 0 and 100.")

    applied = discount_state["applied_discounts"]
    applied.extend(name for name, value in discounts if value > 0)
    total = min(coupon_discount + loyalty_discount, 30)
    return round(price * (1 - total / 100), 2)
