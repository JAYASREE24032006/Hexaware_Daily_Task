from collections import Counter, defaultdict
from src.payment import read_payments, validate_payment
from src.exception import PaymentError


def generate_report(payments):
    failures = Counter()
    totals = defaultdict(float)
    for payment_id, amount, mode in payments:
        row = {"payment_id": payment_id, "amount": amount, "mode": mode}
        try:
            _, value, method = validate_payment(row)
        except (ValueError, TypeError, KeyError, PaymentError) as e:
            failures[type(e).__name__] += 1
        else:
            totals[method] += value
    return failures, dict(sorted(totals.items()))


def csv_report(valid, failures):
    _, totals = generate_report(valid)
    return failures, totals


def format_report(failures, totals):
    lines = ["Failure Summary"]
    lines += [f"{name}: {count}" for name, count in failures.items()]
    lines += ["Payment Summary"]
    lines += [f"{mode}: {value:,.2f}" for mode, value in totals.items()]
    lines += [f"Total Failures: {sum(failures.values())}"]
    lines += [f"Total Amount: {sum(totals.values()):,.2f}"]
    return "\n".join(lines)


def save_report(failures, totals):
    report = format_report(failures, totals)
    with open("data/summary.txt", "w", encoding="utf-8") as file:
        file.write(report + "\n")
    return report
