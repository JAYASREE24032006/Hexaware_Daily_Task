from dataclasses import dataclass


@dataclass
class Order:
    order_id: int
    amount: float
    pincode: str
    stock: int
    coupon_expired: bool
    payment_mode: str
