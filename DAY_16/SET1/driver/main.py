from src.payment import (
    generate_csv, read_payments, check_payment, reconcile_payment
)
from src.error_handling import (
    bare_except_example, swallowing_example, process_payment
)
from src.exception import PaymentError
from src.report import (
    generate_report, csv_report, save_report, format_report
)


def main():
    print("SET 1 - PAYMENT PROCESSING")
    generate_csv()
    print("200 payment records generated")
    valid, failures = read_payments()
    print(f"Valid: {len(valid)} | Invalid: {sum(failures.values())}")
    print("First 3 valid payments:")
    for payment_id, amount, mode in valid[:3]:
        print(payment_id, f"{amount:.2f}", mode)

    print("\nRECONCILIATION AND EXCEPTION HIERARCHY")
    payments = [
        ("P001", 1000, 1000), ("", 500, 500),
        ("P003", -200, -200), ("P004", 1000, 800),
        ("P005", 500, 500)
    ]
    for payment_id, expected, received in payments:
        label = payment_id or "Missing ID"
        try:
            check_payment(payment_id, received)
            reconcile_payment(expected, received)
        except PaymentError as e:
            print(f"{label}: {type(e).__name__}: {e}")
        else:
            print(f"{label}: Reconciliation successful")
        finally:
            print("Processing completed")

    print("\nEXCEPTION HANDLING EXAMPLES")
    print("Bare except:")
    bare_except_example()
    print("Swallowed error:")
    swallowing_example()
    print("Correct handling:")
    for pid, value in [("P001", "500"), ("P002", "abc"),
                       ("P003", "-200"), ("P004", "1000"), ("P005", "0")]:
        process_payment(pid, value)

    print("\nCSV PAYMENT REPORT")
    failures, totals = csv_report(valid, failures)
    print(save_report(failures, totals))
    print("Audit and summary saved in data folder")

    print("\nSAMPLE MULTI-MODE REPORT")
    sample = [
        ("P001", "500", "UPI"), ("P002", "1000", "Card"),
        ("P003", "abc", "Cash"), ("P004", "-200", "UPI"),
        ("P005", "1500", "UPI"), ("P006", "800", "Cash"),
        ("P007", "0", "Card")
    ]
    print(format_report(*generate_report(sample)))


if __name__ == "__main__":
    main()
