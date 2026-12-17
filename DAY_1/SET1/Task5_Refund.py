def greedy_change(coins, amount):
    result = []
    for coin in sorted(coins, reverse=True):
        count, amount = divmod(amount, coin)
        result.extend([coin] * count)
    return result if amount == 0 else None


def dp_change(coins, amount):
    best = [0] + [float("inf")] * amount
    used = [0] * (amount + 1)
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value and best[value - coin] + 1 < best[value]:
                best[value] = best[value - coin] + 1
                used[value] = coin
    if best[amount] == float("inf"):
        return None, best
    result = []
    while amount:
        result.append(used[amount])
        amount -= used[amount]
    return result, best


def main():
    for coins, amount in [
        ([500, 200, 100, 50, 20, 10, 5, 2, 1], 3787),
        ([1, 3, 4], 6),
        ([1, 7, 10], 14)
    ]:
        greedy = greedy_change(coins, amount)
        optimal, table = dp_change(coins, amount)
        print("Denominations:", coins, "| Refund:", amount)
        print("Greedy:", len(greedy), greedy)
        print("DP:", len(optimal), optimal)
        if amount == 6:
            print("DP table:", table)
    print("Greedy is not optimal for every denomination set.")
    print("Greedy sorts d denominations in O(d log d), plus output size.")
    print("DP: O(amount*d) time, O(amount) space.")


if __name__ == "__main__":
    main()
