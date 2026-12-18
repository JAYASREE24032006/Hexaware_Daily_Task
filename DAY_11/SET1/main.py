import csv
from math import isfinite
from pathlib import Path

DATA = Path(__file__).parent
LIMIT = 3


def loan_product(score: int) -> tuple[str, float]:
    match score:
        case n if n >= 800:
            return "Premium", 8.5
        case n if n >= 740:
            return "Preferred", 10.0
        case n if n >= 680:
            return "Standard", 12.5
        case n if n >= 600:
            return "Secured Review", 15.0
        case _:
            return "-", 0.0


def evaluate(a: dict) -> tuple:
    age: int = int(a["age"])
    income: float = float(a["monthly_income"])
    emi: float = float(a["monthly_emi"])
    score: int = int(a["credit_score"])
    job: str = a["employment_type"].strip().lower()
    loans: int = int(a["existing_loans"])
    reasons: list[str] = []
    ratio: float | None = None
    if isfinite(income) and income > 0 and isfinite(emi) and emi >= 0:
        ratio = emi / income

    if not 21 <= age <= 60:
        reasons.append("Age must be 21-60")
    if not isfinite(income) or income <= 0:
        reasons.append("Invalid income")
    if not isfinite(emi) or emi < 0:
        reasons.append("Invalid EMI")
    elif ratio is not None and ratio > 0.50:
        reasons.append("EMI above 50% of income")
    if not 300 <= score <= 900:
        reasons.append("Invalid credit score")
    elif score < 600:
        reasons.append("Credit score below 600")
    if job not in ("salaried", "self_employed"):
        reasons.append("Unsupported employment")
    if not 0 <= loans <= 3:
        reasons.append("Existing loans must be 0-3")

    if reasons:
        return "REJECTED", "-", 0.0, reasons, ratio
    product, rate = loan_product(score)
    return "APPROVED", product, rate, reasons, ratio


def run_tests() -> None:
    with (DATA / "test_cases.csv").open(newline="") as f:
        for t in csv.DictReader(f):
            a = {
                "age": t["age"], "monthly_income": t["income"],
                "monthly_emi": t["emi"], "credit_score": t["score"],
                "employment_type": t["employment"],
                "existing_loans": t["loans"]
            }
            result = evaluate(a)[0]
            assert result == t["expected"]
            print(f"Age {t['age']:>3}, score {t['score']}: {result} - PASS")


def main() -> None:
    with (DATA / "applicants.csv").open(newline="") as f:
        applicants: list[dict] = list(csv.DictReader(f))

    print("SET 1 - LOAN ELIGIBILITY ENGINE")
    print(f"{'ID':<6} {'NAME':<9} {'DECISION':<10} {'EMI/INC':>7} "
          f"{'PRODUCT':<15} RATE")
    approved: list[str] = []
    for a in applicants:
        try:
            status, product, rate, reasons, ratio = evaluate(a)
        except (ValueError, KeyError, TypeError):
            print(f"{a.get('applicant_id')}: Invalid record")
            continue
        percent: str = f"{ratio:.1%}" if ratio is not None else "N/A"
        print(f"{a['applicant_id']:<6} {a['name']:<9} "
              f"{status:<10} {percent:>7} {product:<15} {rate:>5.1f}%")
        if reasons:
            print("       " + "; ".join(reasons))
        else:
            approved.append(a["applicant_id"])
    else:
        print(f"Screening complete: {len(applicants)} records.")

    print("\nDAILY APPROVAL QUEUE")
    count: int = 0
    for applicant_id in approved:
        if count == LIMIT:
            print("Daily limit reached; remaining approvals deferred.")
            break
        print(f"{applicant_id}: Loan approved")
        count += 1
    else:
        print("All eligible applicants processed.")
    print(f"Processed approvals: {count}/{LIMIT}")

    print("\nVALIDATION TESTS")
    run_tests()


if __name__ == "__main__":
    main()
