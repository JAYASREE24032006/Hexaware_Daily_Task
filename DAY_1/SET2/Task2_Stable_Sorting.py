import csv
from pathlib import Path
from time import perf_counter


def insertion_sort(rows):
    data = rows[:]
    shifts = 0
    for i in range(1, len(data)):
        value, j = data[i], i - 1
        while j >= 0 and data[j]["postedAt"] > value["postedAt"]:
            data[j + 1] = data[j]
            j -= 1
            shifts += 1
        data[j + 1] = value
    return data, shifts


def merge_sort(rows):
    if len(rows) < 2:
        return rows[:]
    middle = len(rows) // 2
    left, right = merge_sort(rows[:middle]), merge_sort(rows[middle:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i]["postedAt"] <= right[j]["postedAt"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def selection_sort(rows):
    data = rows[:]
    for i in range(len(data)):
        smallest = min(range(i, len(data)), key=lambda j: data[j]["postedAt"])
        data[i], data[smallest] = data[smallest], data[i]
    return data


def show(label, rows):
    print(label)
    for row in rows:
        print(row["txnId"], row["postedAt"], row["merchant"], row["amount"])


def main():
    with Path(__file__).with_name("transactions.csv").open(newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["account"] == "ACC99999"]
    show("Received order", rows)
    start = perf_counter()
    ins, shifts = insertion_sort(rows)
    print(f"Insertion time: {perf_counter() - start:.6f}s")
    start = perf_counter()
    merged = merge_sort(rows)
    print(f"Merge time: {perf_counter() - start:.6f}s")
    show(f"Insertion ({shifts} shifts)", ins)
    show("Merge sort", merged)
    print("Same results:", ins == merged == sorted(rows, key=lambda x: x["postedAt"]))
    ties = {r["postedAt"] for r in rows
            if sum(t["postedAt"] == r["postedAt"] for t in rows) > 1}
    for name, result in [("Insertion", ins), ("Merge", merged),
                         ("Selection", selection_sort(rows))]:
        print(name, [r["txnId"] for r in result if r["postedAt"] in ties])
    print("Stable sorts preserve the received order of equal timestamps.")
    print("Insertion best O(n), average/worst O(n^2), O(1) in-place.")
    print("Merge all cases O(n log n), O(n) space; both copy input.")


if __name__ == "__main__":
    main()
