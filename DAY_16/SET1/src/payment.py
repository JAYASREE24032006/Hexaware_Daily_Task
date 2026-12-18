import csv
from math import isfinite
from collections import Counter
from src.audit import AuditLog
from src.exception import (
    PaymentError, ValidationError,
    ReconciliationError, InvalidAmountError
)


def generate_csv():
    invalid = {3: "abc", 4: -300, 6: 0}
    with open("data/payments.csv", "w", newline="",
              encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["payment_id", "amount", "mode"])
        for i in range(1, 201):
            writer.writerow([f"P{i:03}", invalid.get(i, i * 100), "UPI"])


def check_payment(payment_id, amount):
    if not payment_id.strip():
        raise ValidationError("Payment ID is missing")
    if not isfinite(amount) or amount <= 0:
        raise InvalidAmountError("Amount must be positive and finite")


def validate_payment(row):
    payment_id = row["payment_id"]
    amount = float(row["amount"])
    mode = row["mode"]
    check_payment(payment_id, amount)
    if not mode.strip():
        raise ValidationError("Payment mode is missing")
    return payment_id, amount, mode


def read_payments():
    valid = []
    failures = Counter()
    with AuditLog("data/audit.txt") as log:
        with open("data/payments.csv", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    payment = validate_payment(row)
                except (ValueError, TypeError, KeyError, PaymentError) as e:
                    failures[type(e).__name__] += 1
                    message = f"{row.get('payment_id')}: {e}"
                    log.write(message + "\n")
                    print(message)
                else:
                    valid.append(payment)
    return valid, failures


def reconcile_payment(expected, received):
    if expected != received:
        raise ReconciliationError("Expected and received amounts differ")
