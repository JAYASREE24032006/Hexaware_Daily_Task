import csv
import random
from pathlib import Path
from time import perf_counter


def linear_search(records, target):
    for row in records:
        if row["patientId"] == target:
            return row
    return None


def binary_search(records, target):
    low, high = 0, len(records) - 1
    while low <= high:
        mid = (low + high) // 2
        key = records[mid]["patientId"]
        if key == target:
            return records[mid]
        if key < target:
            low = mid + 1
        else:
            high = mid - 1
    return None


def main():
    with Path(__file__).with_name("patients.csv").open(newline="") as f:
        records = sorted(csv.DictReader(f), key=lambda row: row["patientId"])
    rng = random.Random(3)
    targets = [rng.choice(records)["patientId"] for _ in range(1000)]
    print("Patients:", len(records), "| Lookups:", len(targets))
    result = []
    for search in (linear_search, binary_search):
        start = perf_counter()
        result.append([search(records, x) for x in targets])
        elapsed = perf_counter() - start
        print(f"{search.__name__}: {elapsed:.5f}s")
    print("Both found same patients:", result[0] == result[1])
    print("Missing patient:", binary_search(records, "P999999"))
    print("Linear O(n); binary O(log n) after sorting; O(1) search space.")


if __name__ == "__main__":
    main()
