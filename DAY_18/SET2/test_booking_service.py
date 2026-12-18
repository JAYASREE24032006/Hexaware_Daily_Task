from datetime import datetime as RealDateTime, timedelta
from unittest.mock import Mock, MagicMock, patch
import pytest
from booking_dao import BookingDAO
from payment_gateway import PaymentGateway
from booking_service import BookingService, is_seat_available

@pytest.fixture
def booking_dao():
    dao = Mock(spec=BookingDAO)
    dao.get_available_seats.return_value = 10
    dao.save_booking.return_value = 101
    return dao

@pytest.fixture
def payment_gateway():
    gateway = MagicMock(spec=PaymentGateway)
    gateway.process_payment.return_value = {"status": "success"}
    return gateway

@pytest.fixture
def booking_service(booking_dao, payment_gateway):
    return BookingService(booking_dao, payment_gateway)

@pytest.fixture
def data():
    return {
        "customer_name": "Jaya",
        "travel_date": RealDateTime.now() + timedelta(days=30),
        "requested_seats": 2, "total_seats": 40,
        "amount": 2400, "payment_method": "UPI"
    }

@pytest.mark.parametrize("available, requested, expected", [
    (10, 2, True), (5, 5, True), (2, 2, True),
    (1, 2, False), (0, 1, False), (20, 15, True)
])
def test_seat_availability(available, requested, expected):
    assert is_seat_available(available, requested) is expected

@pytest.mark.parametrize("available, requested", [
    (-1, 2), (10, 0), ("ten", 2), (10, "two"),
    (True, 2), (10, False)
])
def test_invalid_seat_input(available, requested):
    with pytest.raises(ValueError):
        is_seat_available(available, requested)

@pytest.mark.smoke
@pytest.mark.regression
def test_successful_booking(booking_service, booking_dao,
                            payment_gateway, data):
    result = booking_service.book_ticket(**data)
    assert result["booking_id"] == 101
    assert result["status"] == "confirmed"
    assert result["booking"]["seats"] == 2
    assert result["booking"]["payment_status"] == "success"
    booking_dao.get_available_seats.assert_called_once_with(40)
    payment_gateway.process_payment.assert_called_once_with(
        2400, "UPI"
    )
    booking_dao.save_booking.assert_called_once_with(
        result["booking"]
    )

def test_payment_failure(booking_service, booking_dao,
                         payment_gateway, data):
    payment_gateway.process_payment.side_effect = RuntimeError(
        "Payment gateway unavailable"
    )
    with pytest.raises(RuntimeError, match="gateway unavailable"):
        booking_service.book_ticket(**data)
    payment_gateway.process_payment.assert_called_once_with(
        2400, "UPI"
    )
    booking_dao.save_booking.assert_not_called()

@pytest.mark.regression
@pytest.mark.parametrize("payment", [
    {"status": "failed"}, None, {}, {"status": "pending"}
])
def test_unsuccessful_payment(booking_service, booking_dao,
                              payment_gateway, data, payment):
    payment_gateway.process_payment.return_value = payment
    with pytest.raises(RuntimeError, match="Payment failed"):
        booking_service.book_ticket(**data)
    booking_dao.save_booking.assert_not_called()

def test_database_failure(booking_service, booking_dao,
                          payment_gateway, data):
    booking_dao.save_booking.side_effect = RuntimeError(
        "Database connection lost"
    )
    with pytest.raises(RuntimeError, match="database operation"):
        booking_service.book_ticket(**data)
    payment_gateway.process_payment.assert_called_once_with(
        2400, "UPI"
    )
    booking_dao.save_booking.assert_called_once()

def test_seats_unavailable(booking_service, booking_dao,
                           payment_gateway, data):
    booking_dao.get_available_seats.return_value = 1
    with pytest.raises(ValueError, match="not available"):
        booking_service.book_ticket(**data)
    payment_gateway.process_payment.assert_not_called()
    booking_dao.save_booking.assert_not_called()

@patch("booking_service.datetime.datetime")
def test_past_travel_date(clock, booking_service, booking_dao,
                          payment_gateway, data):
    clock.now.return_value = RealDateTime(2027, 1, 10, 12)
    data["travel_date"] = RealDateTime(2027, 1, 9)
    with pytest.raises(ValueError, match="future"):
        booking_service.book_ticket(**data)
    booking_dao.get_available_seats.assert_not_called()
    payment_gateway.process_payment.assert_not_called()

@patch("booking_service.datetime.datetime")
def test_future_travel_date(clock, booking_service, booking_dao,
                            data):
    clock.now.return_value = RealDateTime(2027, 1, 10, 12)
    data["travel_date"] = RealDateTime(2027, 1, 11)
    result = booking_service.book_ticket(**data)
    assert result["status"] == "confirmed"
    booking_dao.save_booking.assert_called_once()

@pytest.mark.parametrize("field, value, error", [
    ("customer_name", "", "Customer name"),
    ("customer_name", "  ", "Customer name"),
    ("customer_name", None, "Customer name"),
    ("travel_date", "2027-01-15", "travel date"),
    ("total_seats", -10, "negative"),
    ("total_seats", "forty", "integer"),
    ("total_seats", True, "integer")
])
def test_invalid_booking(booking_service, booking_dao,
                         payment_gateway, data, field, value, error):
    data[field] = value
    with pytest.raises(ValueError, match=error):
        booking_service.book_ticket(**data)
    booking_dao.get_available_seats.assert_not_called()
    payment_gateway.process_payment.assert_not_called()

@pytest.mark.parametrize("field, value, error", [
    ("amount", 0, "positive"),
    ("payment_method", "", "payment method"),
    ("payment_method", None, "payment method")
])
def test_invalid_payment_data(booking_service, payment_gateway,
                              data, field, value, error):
    data[field] = value
    with pytest.raises(ValueError, match=error):
        booking_service.book_ticket(**data)
    payment_gateway.process_payment.assert_not_called()

def test_seat_check_database_failure(booking_service, booking_dao,
                                     payment_gateway, data):
    booking_dao.get_available_seats.side_effect = RuntimeError(
        "Database unavailable"
    )
    with pytest.raises(RuntimeError, match="Database unavailable"):
        booking_service.book_ticket(**data)
    payment_gateway.process_payment.assert_not_called()
    booking_dao.save_booking.assert_not_called()

def test_dao_counts_seats():
    dao = BookingDAO()
    assert dao.get_available_seats(10) == 10
    booking_id = dao.save_booking({"seats": 3})
    dao.save_booking({"seats": 2})
    assert dao.get_available_seats(10) == 5
    assert dao.get_available_seats(2) == 0
    assert dao.get_booking(booking_id) == {"seats": 3}
    assert dao.get_booking(99) is None

def test_payment_gateway():
    gateway = PaymentGateway()
    result = gateway.process_payment(2400, "UPI")
    assert result == {"status": "success", "amount": 2400,
                      "payment_method": "UPI"}
    with pytest.raises(ValueError):
        gateway.process_payment(0, "UPI")
