from dataclasses import dataclass
from datetime import datetime, timedelta
from functools import total_ordering
from heapq import heapify, heappop


@dataclass(frozen=True)
class Registration:
    learner_id: str
    name: str
    course: str
    senior: bool
    registered_at: datetime
    score: int
    completed_courses: frozenset

    @property
    def duplicate_key(self):
        return (self.learner_id.strip().casefold(),
                self.course.strip().casefold())


@total_ordering
@dataclass(frozen=True)
class RosterLearner:
    name: str
    course: str
    score: int

    def order_key(self):
        return self.course, -self.score, self.name.casefold()

    def __eq__(self, other):
        if not isinstance(other, RosterLearner):
            return NotImplemented
        return self.order_key() == other.order_key()

    def __lt__(self, other):
        if not isinstance(other, RosterLearner):
            return NotImplemented
        return self.order_key() < other.order_key()

    def __hash__(self):
        return hash(self.order_key())


PREREQUISITES = frozenset({"Python Basics", "Programming Logic"})


def sample_registrations():
    full = PREREQUISITES
    basics = frozenset({"Python Basics"})
    logic = frozenset({"Programming Logic"})
    rows = [
        ("L01", "Asha", "Python Advanced", True, 0, 92, full),
        ("L02", "Bala", "Python Advanced", False, 1, 88, basics),
        ("L03", "Charan", "Data Analytics", True, 2, 85, full),
        ("L04", "Divya", "Python Advanced", True, 3, 95, full),
        ("L05", "Eshan", "Data Analytics", False, 4, 91, full),
        ("L06", "Farah", "Data Analytics", True, 5, 89, full),
        ("L02", "Bala", "Python Advanced", False, 6, 88, basics),
        ("L07", "Gokul", "Python Advanced", False, 7, 79, logic),
        ("L08", "Hema", "Data Analytics", True, 8, 94, full),
        ("L09", "Imran", "Python Advanced", True, 9, 87, full),
        ("L10", "Jaya", "Data Analytics", False, 10, 90, full),
        ("L11", "Kiran", "Python Advanced", False, 11, 83, full)
    ]
    start = datetime(2026, 10, 14, 8, 0)
    return [Registration(i, n, c, s, start + timedelta(minutes=m), p, d)
            for i, n, c, s, m, p, d in rows]


def remove_duplicates(registrations):
    seen = set()
    unique = []
    for r in registrations:
        if r.duplicate_key not in seen:
            seen.add(r.duplicate_key)
            unique.append(r)
    return unique


def promotion_order(registrations):
    heap = [(not r.senior, r.registered_at, r.learner_id, i, r)
            for i, r in enumerate(registrations)]
    heapify(heap)
    while heap:
        yield heappop(heap)[-1]


def learner_batches(learners, size):
    if size <= 0:
        raise ValueError("Batch size must be positive")
    for i in range(0, len(learners), size):
        yield learners[i:i + size]


def main():
    incoming = sample_registrations()
    unique = remove_duplicates(incoming)
    print("SET 3 - COURSE WAITLIST")
    print(f"Received: {len(incoming)} | Unique: {len(unique)}")
    print(f"Duplicates removed: {len(incoming) - len(unique)}")

    ranked = list(promotion_order(unique))
    print("\nWAITLIST PRIORITY ORDER")
    for r in ranked:
        rank = "Senior" if r.senior else "Regular"
        print(f"{rank:<7} | {r.registered_at:%H:%M} | {r.learner_id} | "
              f"{r.name}")

    print("\nSORTED ROSTER")
    roster = [RosterLearner(r.name, r.course, r.score) for r in unique]
    for r in sorted(roster):
        print(f"{r.course:<16} | {r.score:>2} | {r.name}")
    divya = RosterLearner("Divya", "Python Advanced", 95)
    asha = RosterLearner("Asha", "Python Advanced", 92)
    print("Divya ranks before Asha:", divya < asha)

    print("\nLAZY LEARNER BATCHES - SIZE 4")
    for i, batch in enumerate(learner_batches(ranked, 4), 1):
        print(f"Batch {i}: {', '.join(r.name for r in batch)}")

    print("\nPREREQUISITE ELIGIBILITY")
    for r in unique:
        missing = PREREQUISITES - r.completed_courses
        status = "Eligible"
        if missing:
            status = "Missing: " + ", ".join(sorted(missing))
        print(f"{r.name:<7}: {status}")


if __name__ == "__main__":
    main()
