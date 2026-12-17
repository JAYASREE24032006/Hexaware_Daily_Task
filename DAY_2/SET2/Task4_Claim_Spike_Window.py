def longest_run_above(claims, threshold=100):
    left, best_start, best_length = 0, 0, 0
    for right, count in enumerate(claims):
        if count <= threshold:
            left = right + 1
        elif right - left + 1 > best_length:
            best_length = right - left + 1
            best_start = left
    return best_length, best_start


def main():
    claims = [80, 95, 110, 130, 150, 90, 105, 120, 99, 140, 160,
              175, 180, 101, 60, 120, 130]
    length, start = longest_run_above(claims)
    print("Daily claims:", claims)
    print("Longest run:", length, "days")
    print(f"Day {start + 1} to {start + length}")
    print("Values:", claims[start:start + length])
    for sample in ([], [50, 100, 99], [101, 200, 150], [100, 100],
                   [150, 150, 90, 150, 150]):
        print(sample, "->", longest_run_above(sample))
    print("Reset the left pointer whenever a day is at or below 100.")
    print("O(n) time, O(1) extra space.")


if __name__ == "__main__":
    main()
