import csv
from pathlib import Path
from itertools import islice
from time import perf_counter


def bubble_sort(rows, trace=False):
    data = rows[:]
    for end in range(len(data) - 1, 0, -1):
        swapped = False
        for j in range(end):
            if data[j][0] < data[j + 1][0]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        step = len(data) - end
        if trace and step <= 3:
            print("Pass", step, [r[0] for r in data])
        if not swapped:
            break
    return data


def merge_sort(rows):
    if len(rows) < 2:
        return rows[:]
    mid = len(rows) // 2
    left, right = merge_sort(rows[:mid]), merge_sort(rows[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][0] >= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def main():
    sample = [(v, i) for i, v in enumerate([250, 90, 410, 130, 320, 175])]
    print("Initial:", [r[0] for r in sample])
    bubble_sort(sample, True)
    with Path(__file__).with_name("orders.csv").open(newline="") as f:
        rows = [(float(r["amount"]), int(r["orderId"]))
                for r in islice(csv.DictReader(f), 10000)]
    print("Records:", len(rows))
    results = []
    for name, sort in [
        ("Bubble", bubble_sort), ("Merge", merge_sort),
        ("Built-in", lambda a: sorted(a, key=lambda x: x[0], reverse=True))
    ]:
        start = perf_counter()
        result = sort(rows)
        print(f"{name}: {perf_counter() - start:.5f}s")
        results.append(result)
    print("Same ranking:", results[0] == results[1] == results[2])
    print("Top 3 (amount, order ID):", results[0][:3])
    print("Bubble O(n^2) average/worst, O(n) best, O(1) extra for the in-place kernel; O(n) for the input copy.")
    print("Merge O(n log n) time, O(n) extra space.")


if __name__ == "__main__":
    main()
