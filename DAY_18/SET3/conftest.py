import pytest
from discount_engine import discount_state

@pytest.fixture(autouse=True)
def reset_discount_state():
    applied = discount_state["applied_discounts"]
    applied.clear()
    yield
    applied.clear()
