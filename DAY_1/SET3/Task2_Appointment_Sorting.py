import csv
import random
from pathlib import Path
from time import perf_counter


def key(row):
    return int(row["urgency"]), row["arrival"]


def selection_sort(rows, trace=False):
    data, swaps = rows[:], 0
    for i in range(len(data) - 1):
        smallest = i
        for j in range(i + 1, len(data)):
            if key(data[j]) < key(data[smallest]):
                smallest = j
        if smallest != i:
            data[i], data[smallest] = data[smallest], data[i]
            swaps += 1
        if trace and i < 3:
            print("Pass", i + 1, [r["appointmentId"] for r in data])
    return data, swaps


def quick_sort(rows):
    data, swaps = rows[:], 0
    rng = random.Random(5)

    def swap(i, j):
        nonlocal swaps
        if i != j:
            data[i], data[j] = data[j], data[i]
            swaps += 1

    def sort(low, high):
        while low < high:
            pivot = key(data[rng.randint(low, high)])
            left, i, right = low, low, high
            while i <= right:
                if key(data[i]) < pivot:
                    swap(left, i)
                    left += 1
                    i += 1
                elif key(data[i]) > pivot:
                    swap(i, right)
                    right -= 1
                else:
                    i += 1
            if left - low < high - right:
                sort(low, left - 1)
                low = right + 1
            else:
                sort(right + 1, high)
                high = left - 1

    sort(0, len(data) - 1)
    return data, swaps


def main():
    with Path(__file__).with_name("appointments.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    sample = [{"appointmentId": f"A{i}", "urgency": u, "arrival": a}
              for i, (u, a) in enumerate([(3, "09:10"), (2, "09:40"),
                  (1, "08:50"), (4, "08:15"), (1, "08:30"), (2, "09:05")], 1)]
    print("Initial:", [(r["appointmentId"], key(r)) for r in sample])
    selection_sort(sample, True)
    print("Appointments:", len(rows))
    results = []
    for sort in (selection_sort, quick_sort):
        start = perf_counter()
        data, swaps = sort(rows)
        print(f"{sort.__name__}: {swaps:,} swaps, {perf_counter() - start:.5f}s")
        results.append([key(r) for r in data])
    print("Same ranking:", results[0] == results[1] == sorted(map(key, rows)))
    print("Selection O(n^2) all cases; O(1) in-place space.")
    print("Quick average O(n log n), worst O(n^2), O(log n) recursion.")
    print("Both implementations copy the input, using O(n) total extra space.")
    print("Urgency 1 is highest; earlier arrivals come first within urgency.")


if __name__ == "__main__":
    main()
