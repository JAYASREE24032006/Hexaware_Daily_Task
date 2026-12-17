import csv
import random
from pathlib import Path
from time import perf_counter


def load_orders():
    with Path(__file__).with_name("orders.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["orderId"] = int(row["orderId"])
        row["amount"] = float(row["amount"])
    return sorted(rows, key=lambda row: row["orderId"])


def linear_search(orders, target):
    for count, order in enumerate(orders, 1):
        if order["orderId"] == target:
            return order, count
    return None, len(orders)


def binary_search(orders, target):
    low, high, count = 0, len(orders) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        count += 1
        key = orders[mid]["orderId"]
        if key == target:
            return orders[mid], count
        if key < target:
            low = mid + 1
        else:
            high = mid - 1
    return None, count


def benchmark(search, orders, targets):
    start = perf_counter()
    found = [search(orders, target) for target in targets]
    elapsed = perf_counter() - start
    print(f"{search.__name__}: {elapsed:.5f}s, "
          f"average probes {sum(x[1] for x in found) / len(found):.2f}")
    return [x[0] for x in found]


def main():
    orders = load_orders()
    print("Orders:", len(orders))
    last_id = orders[-1]["orderId"]
    print("Worst case ID:", last_id)
    for search in (linear_search, binary_search):
        start = perf_counter()
        row, count = search(orders, last_id)
        print(search.__name__, row, count, "probes",
              f"{(perf_counter() - start) * 1000:.4f}ms")
    rng = random.Random(7)
    targets = [rng.choice(orders)["orderId"] for _ in range(1000)]
    print("1,000 random lookups")
    a = benchmark(linear_search, orders, targets)
    b = benchmark(binary_search, orders, targets)
    print("Same results:", a == b)
    print("Missing ID:", binary_search(orders, 999999))
    print("Linear: O(n); binary: O(log n); both O(1) search space.")
    print("Binary search halves the sorted range each step.")


if __name__ == "__main__":
    main()
