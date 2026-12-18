from typing import Final

TAX_RATE: Final[float] = 0.18
print(f"Original tax rate: {TAX_RATE:.0%}")
TAX_RATE = 0.20
print(f"Runtime reassignment: {TAX_RATE:.0%}")
print("Final is checked by static type checkers, not at runtime.")
