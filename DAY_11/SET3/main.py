import csv
from math import isfinite
from pathlib import Path

DATA = Path(__file__).parent


def bmi_band(height: float, weight: float) -> tuple:
    if not all(isfinite(x) and x > 0 for x in (height, weight)):
        raise ValueError("Height and weight must be positive.")
    bmi: float = weight / height ** 2
    if bmi < 18.5:
        return bmi, "Underweight", 0.02
    elif bmi < 25:
        return bmi, "Normal", 0.0
    elif bmi < 30:
        return bmi, "Overweight", 0.10
    return bmi, "Obese", 0.20


def base_premium(age: int, years: int) -> float:
    if not 18 <= age <= 65 or not 5 <= years <= 30:
        return 0.0
    match age:
        case n if n <= 30:
            base = 5000
        case n if n <= 45:
            base = 7000
        case n if n <= 60:
            base = 9500
        case _:
            base = 12000
    match years:
        case n if n <= 5:
            factor = 0.90
        case n if n <= 10:
            factor = 1.00
        case n if n <= 15:
            factor = 1.10
        case n if n <= 20:
            factor = 1.20
        case _:
            factor = 1.30
    return base * factor


def assess(a: dict) -> tuple:
    age: int = int(a["age"])
    years: int = int(a["policy_years"])
    height: float = float(a["height_m"])
    weight: float = float(a["weight_kg"])
    smoker: str = a["smoker"].strip().lower()
    if smoker not in ("yes", "no"):
        raise ValueError("Smoker must be yes or no.")
    bmi, band, loading = bmi_band(height, weight)
    base: float = base_premium(age, years)
    extra: float = 0.25 if smoker == "yes" else 0
    final: float = base * (1 + loading + extra)
    status: str = "ELIGIBLE" if base > 0 else "INELIGIBLE"
    return bmi, band, base, final, status


def main() -> None:
    with (DATA / "applicants.csv").open(newline="") as f:
        applicants: list[dict] = list(csv.DictReader(f))

    print("SET 3 - INSURANCE PREMIUM BANDS (INR)")
    print(f"{'ID':<6} {'NAME':<8} {'BMI':>5} {'BAND':<12} "
          f"{'BASE':>9} {'FINAL':>9} STATUS")
    for a in applicants:
        try:
            bmi, band, base, final, status = assess(a)
        except (ValueError, KeyError, TypeError) as error:
            print(f"{a.get('applicant_id')}: Invalid record - {error}")
            break
        print(f"{a['applicant_id']:<6} {a['name']:<8} {bmi:>5.1f} "
              f"{band:<12} {base:>9.2f} {final:>9.2f} {status}")
    else:
        print(f"Batch complete: {len(applicants)} records processed.")

    print("\nTYPE CONVERSION TESTS")
    for value in ("42", "forty", ""):
        try:
            print(f"int({value!r}) = {int(value)}")
        except ValueError:
            print(f"int({value!r}) raises ValueError")

    print("\nELIGIBILITY BOUNDARY TESTS")
    for age, years in [(17, 10), (18, 5), (65, 30), (66, 10)]:
        status = "ELIGIBLE" if base_premium(age, years) else "INELIGIBLE"
        print(f"Age {age}, term {years}: {status}")


if __name__ == "__main__":
    main()
