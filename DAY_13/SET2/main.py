from dataclasses import dataclass
from io import StringIO
from time import perf_counter
from typing import Final, Protocol

TAX_RATE: Final[float] = 0.18
RUPEE = "\u20b9"


@dataclass
class InvoiceLine:
    description: str
    quantity: int
    unit_price: float

    @property
    def total(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return (f"{self.description} x {self.quantity}: "
                f"{RUPEE}{self.total:,.2f}")


class Invoice:
    def __init__(self, invoice_no, customer, lines):
        self.invoice_no = invoice_no
        self.customer = customer
        self.lines = lines

    @property
    def subtotal(self):
        return sum(line.total for line in self.lines)

    @property
    def tax(self):
        return round(self.subtotal * TAX_RATE, 2)

    @property
    def grand_total(self):
        return round(self.subtotal + self.tax, 2)

    def render(self):
        rule = "-" * 60
        header = f"{'Item':<22} {'Qty':>4} {'Price':>13} {'Total':>17}"
        rows = []
        for line in self.lines:
            rows.append(f"{line.description:<22} {line.quantity:>4} "
                        f"{line.unit_price:>13,.2f} {line.total:>17,.2f}")
        items = "\n".join(rows)
        subtotal = f"{RUPEE}{self.subtotal:,.2f}"
        tax = f"{RUPEE}{self.tax:,.2f}"
        total = f"{RUPEE}{self.grand_total:,.2f}"
        return f"""INVOICE: {self.invoice_no}
Customer: {self.customer}
{rule}
{header}
{rule}
{items}
{rule}
{'Subtotal':>43} {subtotal:>15}
{'Tax (18%)':>43} {tax:>15}
{'Grand total':>43} {total:>15}"""

    def __str__(self):
        return (f"{self.invoice_no} for {self.customer}: "
                f"{RUPEE}{self.grand_total:,.2f}")

    def __repr__(self):
        return (f"Invoice(no={self.invoice_no!r}, "
                f"customer={self.customer!r}, items={len(self.lines)})")


class Printable(Protocol):
    def to_text(self) -> str: ...


class InvoicePrintable:
    def to_text(self):
        return "Invoice: ready to print"


class ReportPrintable:
    def to_text(self):
        return "Report: ready to print"


def print_document(document: Printable):
    print(document.to_text())


def build_plus(parts):
    result = ""
    for part in parts:
        result += part
    return result


def build_join(parts):
    return "".join(parts)


def build_stringio(parts):
    stream = StringIO()
    for part in parts:
        stream.write(part)
    return stream.getvalue()


def benchmark():
    parts = [f"Line {n:04d}: sample invoice item\n"
             for n in range(1, 1001)]
    expected = build_join(parts)
    print("\nBENCHMARK: 1,000 LINE ITEMS")
    print(f"{'METHOD':<12} {'SECONDS':>11} {'CHARACTERS':>12}")
    methods = [("+= ", build_plus), ("join()", build_join),
               ("StringIO", build_stringio)]
    for label, builder in methods:
        start = perf_counter()
        result = builder(parts)
        elapsed = perf_counter() - start
        assert result == expected
        print(f"{label:<12} {elapsed:>11.6f} {len(result):>12}")
    print("All three builders produce identical text: PASS")


def main():
    lines = [
        InvoiceLine("Laptop stand", 2, 1250),
        InvoiceLine("USB-C cable", 3, 450),
        InvoiceLine("Wireless mouse", 1, 899)
    ]
    invoice = Invoice("INV-2026-001", "Asha Kumar", lines)
    print("SET 2 - INVOICE TEXT FORMATTER")
    print(invoice.render())
    print("\nDUNDER METHODS")
    print("str(invoice):", str(invoice))
    print("repr(invoice):", repr(invoice))
    print("str(line):", str(lines[0]))
    print("repr(line):", repr(lines[0]))
    benchmark()

    print("\nPRINTABLE PROTOCOL")
    print_document(InvoicePrintable())
    print_document(ReportPrintable())
    print(f"Tax rate: {TAX_RATE:.0%} (typing.Final)")


if __name__ == "__main__":
    main()
