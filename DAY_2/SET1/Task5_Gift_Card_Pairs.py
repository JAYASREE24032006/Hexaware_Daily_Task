def gift_card_pairs(values, target):
    left, right = 0, len(values) - 1
    pairs = []
    steps = 0
    while left < right:
        steps += 1
        a, b = values[left], values[right]
        total = a + b
        if total < target:
            left += 1
        elif total > target:
            right -= 1
        else:
            pairs.append((a, b))
            while left < right and values[left] == a:
                left += 1
            while left < right and values[right] == b:
                right -= 1
    return pairs, steps


def main():
    orders = [120, 250, 300, 350, 400, 450, 500, 500, 550,
              600, 650, 700, 800, 900, 950]
    target = 1000
    pairs, steps = gift_card_pairs(orders, target)
    expected = sorted({(a, b) for i, a in enumerate(orders)
                       for b in orders[i + 1:] if a + b == target})
    print("Sorted order values:", orders)
    print("Target:", target)
    print("Unique value pairs:", pairs)
    print("Pointer steps:", steps)
    print("Matches brute force:", pairs == expected)
    print("Empty:", gift_card_pairs([], target))
    print("No match:", gift_card_pairs(orders, 5))
    print("O(n) time, O(1) extra space excluding result.")


if __name__ == "__main__":
    main()
