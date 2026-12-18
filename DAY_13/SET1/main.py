from dataclasses import dataclass
from typing import NamedTuple, Protocol
import csv
import sys


def normalize_email(email):
    return email.strip().casefold()


class Customer:
    def __init__(self, name, email, phone=""):
        self.name = " ".join(name.split()).title()
        self.__email = normalize_email(email)
        self.phone = phone.strip()

    @property
    def email(self):
        return self.__email

    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __repr__(self):
        return f"Customer(name={self.name!r}, email={self.email!r})"

    def __str__(self):
        return f"{self.name} <{self.email}>"

    @classmethod
    def from_csv_line(cls, line):
        name, email, phone = next(csv.reader([line]))
        return cls(name, email, phone)

    @staticmethod
    def is_valid_email(email):
        value = normalize_email(email)
        if value.count("@") != 1 or any(c.isspace() for c in value):
            return False
        local, domain = value.split("@")
        return bool(local and "." in domain and all(domain.split(".")))


@dataclass(frozen=True)
class FrozenCustomer:
    name: str
    email: str

    def __post_init__(self):
        object.__setattr__(self, "email", normalize_email(self.email))


class CustomerTuple(NamedTuple):
    name: str
    email: str


class Notifier(Protocol):
    def send(self, recipient: str, message: str) -> str: ...


class EmailNotifier:
    def send(self, recipient, message):
        return f"Email to {recipient}: {message}"


class SmsNotifier:
    def send(self, recipient, message):
        return f"SMS to {recipient}: {message}"


def notify(service: Notifier, recipient, message):
    print(service.send(recipient, message))


def clean_name(value):
    cleaned = " ".join(value.split()).title()
    first, _, last = cleaned.partition(" ")
    return first, last


def mask_phone(phone):
    digits = "".join(ch for ch in phone if ch.isdigit())
    return "*" * max(0, len(digits) - 4) + digits[-4:]


def main():
    customers = [
        Customer("Asha Kumar", " ASHA@example.com ", "9876543210"),
        Customer("Asha K.", "asha@example.com", "9876500000"),
        Customer("Ravi Das", "RAVI@example.com", "9123456780")
    ]
    unique = set(customers)
    print("SET 1 - CUSTOMER MASTER DEDUPLICATION")
    print(f"Received: {len(customers)} | Unique: {len(unique)}")
    for item in sorted(unique, key=lambda c: c.email):
        print(item)
        print(f"  {item!r}")
    equal_hash = hash(customers[0]) == hash(customers[1])
    print("Equal customer hashes:", equal_hash)

    print("\nVALUE OBJECTS")
    regular = Customer("Asha", "ASHA@example.com")
    frozen = FrozenCustomer("Asha", " ASHA@example.com ")
    named = CustomerTuple("Asha", "asha@example.com")
    same = FrozenCustomer("Asha", "asha@example.com")
    print("Regular has __dict__:", hasattr(regular, "__dict__"))
    print("Frozen equality and hash:", frozen == same,
          hash(frozen) == hash(same))
    print("NamedTuple is a tuple:", isinstance(named, tuple))
    for obj in (regular, frozen, named):
        print(f"{type(obj).__name__}: {sys.getsizeof(obj)} shallow bytes")

    print("\nSTRING HANDLING")
    raw = "  aSHA   kumAR  "
    print(f"Original: {raw!r}")
    print("Cleaned:", " ".join(raw.split()).title())
    print("Split name:", clean_name(raw))
    print("Masked phone:", mask_phone("+91 98765 43210"))
    first = "customer"
    second = "".join(["cus", "tomer"])
    print(f"Equal values: {first == second}; identity: {first is second}")

    print("\nNOTIFIER PROTOCOL")
    notify(EmailNotifier(), "asha@example.com", "Welcome!")
    notify(SmsNotifier(), mask_phone(customers[0].phone), "Welcome!")

    print("\nCLASS AND STATIC METHODS")
    customer = Customer.from_csv_line("Meena Rao, MEENA@example.com, "
                                      "9000012345")
    print(customer)
    print("Valid email:", Customer.is_valid_email(customer.email))
    print("Invalid email:", Customer.is_valid_email("meena@"))


if __name__ == "__main__":
    main()
