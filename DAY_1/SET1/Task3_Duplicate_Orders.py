import csv
from decimal import Decimal
from pathlib import Path
from time import perf_counter


def find_duplicates(rows):
    seen, duplicates = {}, []
    for row in rows:
        key = (row["customerId"], Decimal(row["amount"]),
               row["createdAt"][:16])
        if key in seen:
            duplicates.append((seen[key], row["orderId"], key))
        else:
            seen[key] = row["orderId"]
    return duplicates


def main():
    with Path(__file__).with_name("orders.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    start = perf_counter()
    duplicates = find_duplicates(rows)
    print("Orders scanned:", len(rows))
    print("Duplicates:", len(duplicates))
    for first, second, (customer, amount, minute) in duplicates:
        print(first, second, customer, amount, minute)
    print(f"Time: {perf_counter() - start:.5f}s")
    print("Hash map: O(n) average time, O(n) space.")


if __name__ == "__main__":
    main()
