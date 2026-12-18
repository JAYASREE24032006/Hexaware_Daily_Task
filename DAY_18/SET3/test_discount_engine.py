import pytest
from discount_engine import (
    calculate_final_price, discount_state, DiscountError
)

def test_coupon_and_loyalty_not_double_applied():
    assert calculate_final_price(1000, 10, 5) == 850.00
    assert discount_state["applied_discounts"] == [
        "coupon", "loyalty"
    ]

@pytest.mark.parametrize("coupon, loyalty, expected", [
    (10, 0, 900.00), (0, 5, 950.00), (0, 0, 1000.00)
])
def test_individual_discounts(coupon, loyalty, expected):
    assert calculate_final_price(1000, coupon, loyalty) == expected

@pytest.mark.parametrize("coupon, loyalty, expected", [
    (10, 5, 850.00), (20, 10, 700.00),
    (25, 15, 700.00), (30, 30, 700.00),
    (0, 40, 700.00), (100, 0, 700.00)
])
def test_discount_cap(coupon, loyalty, expected):
    assert calculate_final_price(1000, coupon, loyalty) == expected

@pytest.mark.parametrize("price", [
    0, -100, -1, "invalid", True, float("inf"), float("nan")
])
def test_invalid_price(price):
    with pytest.raises(DiscountError):
        calculate_final_price(price)

@pytest.mark.parametrize("discount", [
    -1, 101, "ten", True, float("inf"), float("nan")
])
def test_invalid_coupon_discount(discount):
    with pytest.raises(DiscountError):
        calculate_final_price(1000, coupon_discount=discount)

def test_invalid_loyalty_discount():
    with pytest.raises(DiscountError):
        calculate_final_price(1000, loyalty_discount=101)

def test_invalid_discount_keeps_state_clean():
    with pytest.raises(DiscountError):
        calculate_final_price(1000, 10, 101)
    assert discount_state["applied_discounts"] == []

def test_discount_state_is_updated():
    calculate_final_price(1200, 10, 5)
    assert discount_state["applied_discounts"] == [
        "coupon", "loyalty"
    ]

def test_state_starts_empty():
    assert discount_state["applied_discounts"] == []

def test_rounding():
    assert calculate_final_price(99.99, 15, 0) == 84.99
