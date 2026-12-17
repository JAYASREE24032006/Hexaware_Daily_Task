def normalized(policy):
    return "".join(policy.split()).casefold()


def find_duplicates(claims):
    seen, duplicates = {}, []
    for claim_id, policy, date in claims:
        key = normalized(policy), date.strip()
        if key in seen:
            duplicates.append((seen[key], claim_id, key))
        else:
            seen[key] = claim_id
    return duplicates


def main():
    claims = [
        ("C001", "pol-1001", "2026-03-10"),
        ("C002", "POL-2002", "2026-03-10"),
        ("C003", "POL-1001", "2026-03-10"),
        ("C004", "POL 3003", "2026-03-11"),
        ("C005", "POL3003", "2026-03-11"),
        ("C006", "POL-1001", "2026-03-12"),
        ("C007", " Pol-2002 ", "2026-03-10"),
        ("C008", "POL-1001", "2026-03-10")
    ]
    for first, second, key in find_duplicates(claims):
        print(first, second, "duplicate:", key)
    print("Empty:", find_duplicates([]))
    print("Different dates:", find_duplicates([("A", "P1", "d1"),
                                               ("B", "P1", "d2")]))
    print("Repeated:", find_duplicates([("A", "P 1", "d1"),
                                         ("B", "p1", "d1"),
                                         ("C", "P1", "d1")]))
    keys = {8: "Claim A", 16: "Claim B"}
    print("Same illustrative bucket:", hash(8) % 8, hash(16) % 8)
    print("Both retained:", keys[8], keys[16])
    print("Dictionary resolves collisions and checks full key equality.")
    print("Average O(n) time for bounded-length keys; O(n) space.")


if __name__ == "__main__":
    main()
