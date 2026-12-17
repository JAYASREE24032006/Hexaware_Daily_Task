def linear_search(ids, target):
    for i, value in enumerate(ids):
        if value == target:
            return i, i + 1
    return -1, len(ids)


def binary_search(ids, target):
    low, high, count = 0, len(ids) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        count += 1
        if ids[mid] == target:
            return mid, count
        if ids[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, count


def main():
    ids = list(range(500001, 600001))
    n = len(ids)
    binary_average = sum(binary_search(ids, x)[1] for x in ids) / n
    cases = [
        ("Best", linear_search(ids, ids[0])[1],
         binary_search(ids, ids[(n - 1) // 2])[1]),
        ("Average", (n + 1) / 2, binary_average),
        ("Worst", linear_search(ids, 999999)[1],
         binary_search(ids, 999999)[1])
    ]
    print("Transaction IDs:", n)
    print(f"{'Case':<10}{'Linear':>15}{'Binary':>15}")
    for name, linear, binary in cases:
        print(f"{name:<10}{linear:>15,.2f}{binary:>15,.2f}")
    print("Maximum probes:", n.bit_length())
    print("Linear: O(1)/O(n)/O(n); binary: O(1)/O(log n)/O(log n).")
    print("Both use O(1) extra space.")


if __name__ == "__main__":
    main()
