import datetime
from datetime import datetime as DateTime

def is_seat_available(available_seats, requested_seats):
    if type(available_seats) is not int:
        raise ValueError("Available seats must be an integer.")
    if type(requested_seats) is not int:
        raise ValueError("Requested seats must be an integer.")
    if available_seats < 0:
        raise ValueError("Available seats cannot be negative.")
    if requested_seats <= 0:
        raise ValueError("Requested seats must be positive.")
    return requested_seats <= available_seats

class BookingService:
    def __init__(self, booking_dao, payment_gateway):
        self.booking_dao = booking_dao
        self.payment_gateway = payment_gateway

    def book_ticket(self, customer_name, travel_date,
                    requested_seats, total_seats, amount,
                    payment_method):
        if not isinstance(customer_name, str):
            raise ValueError("Customer name cannot be empty.")
        if not customer_name.strip():
            raise ValueError("Customer name cannot be empty.")
        if not isinstance(travel_date, DateTime):
            raise ValueError("Invalid travel date.")
        if travel_date <= datetime.datetime.now():
            raise ValueError("Travel date must be in the future.")
        if type(total_seats) is not int:
            raise ValueError("Total seats must be an integer.")
        if total_seats < 0:
            raise ValueError("Total seats cannot be negative.")

        dao = self.booking_dao
        gateway = self.payment_gateway
        available = dao.get_available_seats(total_seats)
        if not is_seat_available(available, requested_seats):
            raise ValueError("Requested seats are not available.")
        if amount <= 0:
            raise ValueError("Booking amount must be positive.")
        if not isinstance(payment_method, str):
            raise ValueError("Invalid payment method.")
        if not payment_method.strip():
            raise ValueError("Invalid payment method.")

        payment = gateway.process_payment(amount, payment_method)
        if not payment or payment.get("status") != "success":
            raise RuntimeError("Payment failed.")

        booking = dict(
            customer_name=customer_name, travel_date=travel_date,
            seats=requested_seats, amount=amount,
            payment_method=payment_method, payment_status="success"
        )
        try:
            booking_id = dao.save_booking(booking)
        except Exception as exc:
            raise RuntimeError(
                "Booking database operation failed."
            ) from exc
        return dict(booking_id=booking_id, status="confirmed",
                    booking=booking)
