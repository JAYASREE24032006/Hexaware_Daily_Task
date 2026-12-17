import csv
from pathlib import Path
from time import perf_counter


def brute_force(values):
    if not values:
        raise ValueError("Empty input")
    low = high = values[0]
    for i in range(1, len(values)):
        value = values[i]
        if value < low:
            low = value
        if value > high:
            high = value
    return low, high, 2 * (len(values) - 1)


def divide_conquer(values, left, right):
    if left > right:
        raise ValueError("Empty input")
    if left == right:
        return values[left], values[left], 0
    if right == left + 1:
        a, b = values[left], values[right]
        return (a, b, 1) if a <= b else (b, a, 1)
    middle = (left + right) // 2
    lo1, hi1, c1 = divide_conquer(values, left, middle)
    lo2, hi2, c2 = divide_conquer(values, middle + 1, right)
    return min(lo1, lo2), max(hi1, hi2), c1 + c2 + 2


def main():
    with Path(__file__).with_name("transactions.csv").open(newline="") as f:
        values = [float(row["amount"]) for row in csv.DictReader(f)]
    print("Transactions:", len(values))
    start = perf_counter()
    brute = brute_force(values)
    print("Brute force:", brute, f"{perf_counter() - start:.5f}s")
    start = perf_counter()
    divide = divide_conquer(values, 0, len(values) - 1)
    print("Divide and conquer:", divide, f"{perf_counter() - start:.5f}s")
    print("Same minimum and maximum:", brute[:2] == divide[:2])
    print("Fewer comparisons:", brute[2] - divide[2])
    print("Both O(n) time; brute O(1) space, divide O(log n) stack.")


if __name__ == "__main__":
    main()
