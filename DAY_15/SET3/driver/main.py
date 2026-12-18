from datetime import datetime, date
from zoneinfo import ZoneInfo
from src.invoice import Invoice
from src.invoice_service import (
    calculate_due_date, calculate_overdue_days, get_overdue_invoices,
    find_invoice_by_id, display_invoice
)
from src.timezone_service import convert_timezone, is_aware
from src.workingday import next_working_day


def main():
    invoices = [
        Invoice(101, "Arun", 50000, datetime(2026, 11, 1)),
        Invoice(102, "Kumar", 30000, datetime(2026, 10, 27)),
        Invoice(103, "Ravi", 60000, datetime(2026, 11, 1)),
        Invoice(104, "Priya", 20000, datetime(2026, 11, 15)),
        Invoice(105, "Divya", 40000, datetime(2026, 10, 22))
    ]
    invoice = invoices[0]
    current = datetime(2026, 12, 6)
    due = calculate_due_date(invoice.invoice_date)
    days = calculate_overdue_days(due, current)

    print("SET 3 - INVOICE DATE AND TIME MANAGEMENT")
    print("INVOICE DETAILS")
    display_invoice(invoice)
    print("Due date:", due.date())
    print("Current date:", current.date())
    print("Overdue days:", days)
    print("Status:", "Overdue" if days > 0 else "Not overdue")

    print("\nTIMEZONE CONVERSION")
    naive = datetime(2026, 12, 2, 12, 0)
    utc = naive.replace(tzinfo=ZoneInfo("UTC"))
    india = convert_timezone(utc, "Asia/Kolkata")
    ny = convert_timezone(utc, "America/New_York")
    print("Naive:", naive, "| Aware:", is_aware(naive))
    print("UTC:", utc, "| Aware:", is_aware(utc))
    print("India:", india)
    print("New York:", ny)
    print("Back to UTC:", convert_timezone(india, "UTC"))

    print("\nNEXT WORKING DAY")
    friday = datetime(2026, 12, 4)
    holidays = [date(2026, 12, 7), date(2026, 12, 25)]
    working_day = next_working_day(friday, holidays)
    print("Current date:", friday.date())
    print("Next working day:", working_day.date())
    print("Day:", working_day.strftime("%A"))

    print("\nINVOICE LOOKUP")
    try:
        search_id = int(input("Enter Invoice ID: "))
        display_invoice(find_invoice_by_id(invoices[:3], search_id))
    except (ValueError, EOFError):
        print("Invalid invoice ID")

    print("\nOVERDUE INVOICES")
    print("ID    CUSTOMER       AMOUNT    DAYS")
    for item, overdue_days in get_overdue_invoices(invoices, current):
        print(f"{item.invoice_id:<5} {item.customer_name:<10} "
              f"{item.amount:>12,.2f} {overdue_days:>7}")


if __name__ == "__main__":
    main()
