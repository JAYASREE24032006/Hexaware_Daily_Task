from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
from heapq import heapify, heappop
from operator import attrgetter


@dataclass(frozen=True)
class Ticket:
    number: int
    user: str
    summary: str
    category: str
    priority: int
    created_at: datetime
    resolved: bool = False

    @property
    def duplicate_key(self):
        return self.user.strip().casefold(), self.summary.strip().casefold()


def make_tickets():
    rows = [
        ("asha", "Cannot login", "Access", 5, False),
        ("ben", "Payment failed", "Billing", 4, False),
        ("asha", "Cannot login", "Access", 3, True),
        ("cara", "App is slow", "Performance", 3, False),
        ("david", "Reset password", "Access", 2, True),
        ("ella", "Invoice missing", "Billing", 4, False),
        ("ben", "Refund status", "Billing", 2, False),
        ("farah", "Page not loading", "Technical", 5, False),
        ("george", "Update profile", "Account", 1, True),
        ("hari", "Cannot login", "Access", 4, False),
        ("isha", "Export error", "Technical", 3, False),
        ("james", "Slow checkout", "Performance", 4, False),
        ("kavya", "Wrong address", "Account", 2, True),
        ("liam", "Payment failed", "Billing", 5, False),
        ("maya", "App crash", "Technical", 5, False),
        ("noah", "Subscription query", "Billing", 1, True),
        ("olivia", "Cannot login", "Access", 2, False),
        ("priya", "Email change", "Account", 2, False),
        ("quinn", "Search issue", "Technical", 3, False),
        ("rahul", "Delivery delay", "Shipping", 4, False),
        ("sara", "Refund status", "Billing", 3, False),
        ("tariq", "App is slow", "Performance", 5, False),
        ("uma", "Missing points", "Account", 1, True),
        ("vikram", "Payment failed", "Billing", 3, False),
        ("wendy", "Cannot login", "Access", 5, False),
        ("xavier", "Upload failed", "Technical", 2, False),
        ("yara", "Delivery delay", "Shipping", 3, False),
        ("zane", "Profile locked", "Access", 4, False),
        ("ben", "Payment failed", "Billing", 2, True),
        ("cara", "App is slow", "Performance", 2, True)
    ]
    start = datetime(2026, 10, 14, 9, 0)
    return [Ticket(1001 + i, u, s, c, p,
                   start + timedelta(minutes=7 * i), r)
            for i, (u, s, c, p, r) in enumerate(rows)]


def remove_duplicates(tickets):
    unique = {}
    for t in sorted(tickets, key=attrgetter("created_at", "number")):
        unique.setdefault(t.duplicate_key, t)
    return list(unique.values())


def priority_key(ticket):
    return -ticket.priority, ticket.created_at, ticket.number


def make_queue(tickets):
    queue = [(*priority_key(t), i, t) for i, t in enumerate(tickets)]
    heapify(queue)
    return queue


class UnresolvedTicketIterator:
    def __init__(self, tickets):
        self._tickets = iter(tickets)

    def __iter__(self):
        return self

    def __next__(self):
        for ticket in self._tickets:
            if not ticket.resolved:
                return ticket
        raise StopIteration


def main():
    tickets = make_tickets()
    unique = remove_duplicates(tickets)
    ordered = sorted(unique, key=priority_key)
    print("SET 1 - SUPPORT TICKET QUEUE")
    print(f"Input: {len(tickets)} | Unique: {len(unique)}")
    print(f"Duplicates removed: {len(tickets) - len(unique)}")

    print("\nSORTED TICKETS - FIRST 8")
    for t in ordered[:8]:
        print(f"{t.number} | P{t.priority} | {t.created_at:%H:%M} | "
              f"{t.user:<6} | {t.summary}")

    queue = make_queue(unique)
    print("\nHEAP PRIORITY ORDER - FIRST 8")
    for _ in range(min(8, len(queue))):
        t = heappop(queue)[-1]
        print(f"{t.number} | P{t.priority} | {t.user:<6} | {t.summary}")

    categories = Counter(t.category for t in unique)
    users = defaultdict(int)
    for t in unique:
        users[t.user] += 1
    print("\nTICKETS PER CATEGORY")
    for name, count in sorted(categories.items()):
        print(f"{name:<12}: {count}")
    print("\nTICKETS PER USER")
    counts = [f"{name}: {count}" for name, count in sorted(users.items())]
    for i in range(0, len(counts), 4):
        print(" | ".join(counts[i:i + 4]))

    unresolved = list(UnresolvedTicketIterator(unique))
    print(f"\nUnresolved tickets: {len(unresolved)}")
    print("First 5 unresolved:", [t.number for t in unresolved[:5]])


if __name__ == "__main__":
    main()
