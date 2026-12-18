import csv
import sys
from math import isfinite
from pathlib import Path

DATA = Path(__file__).parent


def energy_charge(units: float) -> float:
    if not isfinite(units) or units < 0:
        raise ValueError("Units must be a non-negative number.")
    if units <= 100:
        return units * 3
    elif units <= 200:
        return 300 + (units - 100) * 4.5
    elif units <= 400:
        return 750 + (units - 200) * 6
    return 1950 + (units - 400) * 7.5


def fixed_charge(category: str) -> float:
    match category.strip().lower():
        case "domestic":
            return 50
        case "commercial":
            return 150
        case "industrial":
            return 500
        case _:
            raise ValueError("Invalid consumer category.")


def calculate_bill(units: float, category: str,
                   late: bool = False, online: bool = False) -> tuple:
    energy: float = energy_charge(units)
    fixed: float = fixed_charge(category)
    subtotal: float = energy + fixed
    surcharge: float = subtotal * 0.05 if late else 0
    rebate: float = subtotal * 0.02 if online else 0
    total: float = subtotal + surcharge - rebate
    return energy, fixed, surcharge, rebate, total


def run_tests() -> None:
    with (DATA / "boundary_tests.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            units: float = float(row["units"])
            expected: float = float(row["expected_energy_charge"])
            actual: float = energy_charge(units)
            assert abs(actual - expected) < 0.001
            print(f"{units:>6.0f} {actual:>12.2f} {expected:>12.2f} PASS")


def interactive() -> None:
    print("\nEnter a reading (q to quit)")
    while True:
        raw: str = input("Units: ").strip()
        if raw.lower() == "q":
            break
        try:
            total: float = calculate_bill(float(raw), "domestic")[-1]
            print(f"Total bill: INR {total:.2f}")
        except ValueError as error:
            print(f"Invalid reading: {error}")


def main() -> None:
    print("SET 2 - UTILITY BILLING CALCULATOR")
    print("\nBOUNDARY TESTS (INR)")
    print(f"{'UNITS':>6} {'ACTUAL':>12} {'EXPECTED':>12} STATUS")
    run_tests()

    print("\nCONSUMER BILLS - 250 UNITS (INR)")
    print("CATEGORY       ENERGY   FIXED    LATE  REBATE     TOTAL")
    for category in ("domestic", "commercial", "industrial"):
        e, f, s, r, t = calculate_bill(250, category, True, True)
        print(f"{category:<12} {e:>8.2f} {f:>7.2f} "
              f"{s:>7.2f} {r:>7.2f} {t:>9.2f}")

    readings: list[int] = [120, 98, 145, 201, 180, 220,
                           310, 275, 401, 390, 160, 110]
    print("\n12-MONTH ENERGY STATEMENT (INR)")
    for month, units in enumerate(readings, 1):
        print(f"Month {month:02d}: {units:>3} units - "
              f"{energy_charge(units):>8.2f}")

    if "--interactive" in sys.argv:
        interactive()


if __name__ == "__main__":
    main()
