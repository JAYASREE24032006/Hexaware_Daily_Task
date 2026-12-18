from src.payment import check_payment
from src.exception import PaymentError


def bare_except_example():
    try:
        float("abc")
    except:
        print("Something went wrong")


def swallowing_example():
    try:
        float("abc")
    except ValueError:
        pass
    print("Processing completed despite invalid input")


def process_payment(payment_id, value):
    try:
        amount = float(value)
        check_payment(payment_id, amount)
    except (ValueError, PaymentError) as e:
        print(f"{payment_id}: {type(e).__name__}: {e}")
    else:
        print(f"{payment_id}: Payment successful - {amount:.2f}")
    finally:
        print("Processing completed")
