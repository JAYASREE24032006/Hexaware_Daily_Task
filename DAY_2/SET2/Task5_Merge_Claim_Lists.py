def merge_sorted(north, south):
    merged = []
    i = j = 0
    while i < len(north) and j < len(south):
        if north[i] <= south[j]:
            merged.append(north[i])
            i += 1
        else:
            merged.append(south[j])
            j += 1
    merged.extend(north[i:])
    merged.extend(south[j:])
    return merged


def main():
    north = [1002, 1015, 1020, 1033, 1050, 1077]
    south = [1001, 1015, 1040, 1041, 1099]
    print("North:", north)
    print("South:", south)
    result = merge_sorted(north, south)
    print("Merged:", result)
    print("Matches expected:", result == sorted(north + south))
    for first, second in [([], [3, 5]), ([2, 4], []), ([], []),
                          ([5, 5, 7], [5, 7, 7]), ([1, 2], [8, 9])]:
        print(first, second, "->", merge_sorted(first, second))
    print("Merge keeps duplicates and does not re-sort inputs.")
    print("O(n+m) time, O(n+m) result storage.")


if __name__ == "__main__":
    main()
