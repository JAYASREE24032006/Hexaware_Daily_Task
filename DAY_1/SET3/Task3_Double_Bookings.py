import csv
from pathlib import Path
from time import perf_counter


def with_hash_set(rows):
    seen, duplicates = set(), []
    for row in rows:
        key = row["patientId"], row["slot"]
        if key in seen:
            duplicates.append(row)
        else:
            seen.add(key)
    return duplicates


def with_list_scan(rows):
    seen, duplicates = [], []
    for row in rows:
        key = row["patientId"], row["slot"]
        if key in seen:
            duplicates.append(row)
        else:
            seen.append(key)
    return duplicates


def main():
    with Path(__file__).with_name("bookings.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    print("Bookings:", len(rows))
    start = perf_counter()
    a = with_hash_set(rows)
    print("Hash set:", f"{perf_counter() - start:.5f}s")
    start = perf_counter()
    b = with_list_scan(rows)
    print("List scan:", f"{perf_counter() - start:.5f}s")
    print("Double bookings:", len(a))
    for row in a:
        print(row["bookingId"], row["patientId"], row["slot"])
    print("Both methods agree:", a == b)
    print("Hash set average O(n), list scan O(n^2), both O(n) space.")


if __name__ == "__main__":
    main()
