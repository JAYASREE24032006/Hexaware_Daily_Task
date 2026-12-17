import csv
from datetime import datetime
from decimal import Decimal
from pathlib import Path


def find_duplicate_postings(rows):
    last_seen, duplicates = {}, []
    for row in sorted(rows, key=lambda x: x["postedAt"]):
        key = row["account"], Decimal(row["amount"]), row["merchant"]
        current = datetime.fromisoformat(row["postedAt"])
        if key in last_seen:
            previous, txn_id = last_seen[key]
            gap = int((current - previous).total_seconds())
            if gap <= 60:
                duplicates.append((txn_id, row["txnId"], key, gap))
        last_seen[key] = current, row["txnId"]
    return duplicates


def main():
    with Path(__file__).with_name("transactions.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    duplicates = find_duplicate_postings(rows)
    print("Transactions scanned:", len(rows))
    print("Duplicate postings:", len(duplicates))
    for first, second, (account, amount, merchant), gap in duplicates:
        print(first, second, account, amount, merchant, f"{gap}s apart")
    print("Sort O(n log n); hash scan O(n) average; O(n) space.")
    print("Latest posting per key is enough after chronological sorting.")


if __name__ == "__main__":
    main()
