from abc import ABC, abstractmethod
from enum import Enum
from math import isfinite


class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


class Vehicle(ABC):
    vehicle_type: VehicleType

    def __init__(self, registration, mileage):
        self.registration_number = registration
        self.mileage = mileage

    @property
    def registration_number(self):
        return self.__registration

    @registration_number.setter
    def registration_number(self, value):
        if not value.strip():
            raise ValueError("Registration number cannot be blank.")
        self.__registration = value.strip().upper()

    @property
    def mileage(self):
        return self.__mileage

    @mileage.setter
    def mileage(self, value):
        if not isfinite(value) or value < 0:
            raise ValueError("Mileage must be a non-negative number.")
        self.__mileage = value

    @abstractmethod
    def daily_rate(self):
        pass

    @abstractmethod
    def late_fee(self, days):
        pass


class Car(Vehicle):
    vehicle_type = VehicleType.CAR

    def daily_rate(self):
        return 2500

    def late_fee(self, days):
        return max(days, 0) * 500


class Bike(Vehicle):
    vehicle_type = VehicleType.BIKE

    def daily_rate(self):
        return 800

    def late_fee(self, days):
        return max(days, 0) * 150


class Van(Vehicle):
    vehicle_type = VehicleType.VAN

    def daily_rate(self):
        return 4000

    def late_fee(self, days):
        return max(days, 0) * 750


class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name


class Rental:
    def __init__(self, vehicle, customer, days, late_days=0):
        if days <= 0 or late_days < 0:
            raise ValueError("Invalid rental duration or late days.")
        self.vehicle: Vehicle = vehicle
        self.customer: Customer = customer
        self.days = days
        self.late_days = late_days

    def amount(self):
        rent = self.days * self.vehicle.daily_rate()
        return rent + self.vehicle.late_fee(self.late_days)


def main():
    customers = [
        Customer("C01", "Anu"), Customer("C02", "Bala"),
        Customer("C03", "Chitra"), Customer("C04", "Deepak")
    ]
    rentals = [
        Rental(Car("tn01ab1234", 18000), customers[0], 3, 1),
        Rental(Bike("TN02CD2345", 9200), customers[1], 2),
        Rental(Van("TN03EF3456", 41000), customers[2], 4, 2),
        Rental(Car("TN04GH4567", 22000), customers[3], 1)
    ]
    print("SET 2 - VEHICLE RENTAL INVOICE (INR)")
    print("TYPE  REGISTRATION CUSTOMER DAYS LATE      AMOUNT")
    for r in rentals:
        v = r.vehicle
        print(f"{v.vehicle_type.value:<5} {v.registration_number:<12} "
              f"{r.customer.name:<8} {r.days:>4} {r.late_days:>4} "
              f"{r.amount():>11,.2f}")
    total = sum(r.amount() for r in rentals)
    print(f"Total revenue: {total:,.2f}")

    print("\nVALIDATION TESTS")
    for registration, mileage in [("", 100), ("TN05JK5678", -10)]:
        try:
            Car(registration, mileage)
        except ValueError as error:
            print(f"{error} - PASS")
    try:
        Rental(rentals[0].vehicle, customers[0], 0)
    except ValueError as error:
        print(f"{error} - PASS")


if __name__ == "__main__":
    main()
