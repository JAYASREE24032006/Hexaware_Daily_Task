from abc import ABC, abstractmethod
from enum import Enum


class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


class Policy(ABC):
    def __init__(self, number, holder, status: PolicyStatus):
        self.policy_number = number
        self.holder = holder
        self.status = status

    @property
    def policy_number(self):
        return self.__policy_number

    @policy_number.setter
    def policy_number(self, number):
        number = number.strip()
        if not number:
            raise ValueError("Policy number cannot be empty.")
        self.__policy_number = number

    @abstractmethod
    def calculate_premium(self) -> float:
        pass


class MotorPolicy(Policy):
    def __init__(self, number, holder, status, vehicle_value):
        super().__init__(number, holder, status)
        self.vehicle_value = vehicle_value

    def calculate_premium(self):
        return self.vehicle_value * 0.03


class HealthPolicy(Policy):
    def __init__(self, number, holder, status, age, coverage):
        super().__init__(number, holder, status)
        self.age = age
        self.coverage = coverage

    def calculate_premium(self):
        factor = 1 + max(self.age - 40, 0) * 0.02
        return self.coverage * 0.01 * factor


class TravelPolicy(Policy):
    def __init__(self, number, holder, status, days, risk):
        super().__init__(number, holder, status)
        self.days = days
        self.risk = risk

    def calculate_premium(self):
        return self.days * 250 * self.risk


class HomePolicy(Policy):
    def __init__(self, number, holder, status, home_value):
        super().__init__(number, holder, status)
        self.home_value = home_value

    def calculate_premium(self):
        return self.home_value * 0.005


def collection_report():
    collections = [
        [12000, 15000, 13500],
        [18000, 17500, 19000],
        [9000, 11000, 10500]
    ]
    print("\nMONTHLY PREMIUM COLLECTION (INR)")
    for region, row in zip(["North", "South", "West"], collections):
        print(f"{region:<7} row total: {sum(row):,.2f}")
    for month, column in zip(["Jan", "Feb", "Mar"], zip(*collections)):
        print(f"{month:<7} column total: {sum(column):,.2f}")
    print(f"Overall total: {sum(map(sum, collections)):,.2f}")


def main():
    s = PolicyStatus
    policies: list[Policy] = [
        MotorPolicy("M-101", "Arun", s.ACTIVE, 800000),
        HealthPolicy("H-102", "Bala", s.ACTIVE, 45, 500000),
        TravelPolicy("T-103", "Chitra", s.ACTIVE, 7, 1.2),
        MotorPolicy("M-104", "Divya", s.DRAFT, 600000),
        HealthPolicy("H-105", "Eshan", s.LAPSED, 35, 300000),
        TravelPolicy("T-106", "Farah", s.ACTIVE, 12, 1.5),
        MotorPolicy("M-107", "Gokul", s.CANCELLED, 450000),
        HealthPolicy("H-108", "Hema", s.ACTIVE, 60, 750000)
    ]
    print("SET 1 - INSURANCE POLICY PREMIUM REPORT (INR)")
    print("POLICY   HOLDER   STATUS        PREMIUM")
    for p in policies:
        print(f"{p.policy_number:<8} {p.holder:<8} "
              f"{p.status.value:<10} {p.calculate_premium():>12,.2f}")

    collection_report()
    home = HomePolicy("HM-109", "Irfan", s.ACTIVE, 4000000)
    print(f"\nNew home policy: {home.calculate_premium():,.2f}")
    try:
        home.policy_number = " "
    except ValueError as error:
        print(f"Validation: {error} - PASS")


if __name__ == "__main__":
    main()
