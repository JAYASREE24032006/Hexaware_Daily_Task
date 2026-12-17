from bisect import bisect_right


def to_minutes(value):
    hours, mins = map(int, value.split(":"))
    return hours * 60 + mins


def fmt(minutes):
    return f"{minutes // 60:02}:{minutes % 60:02}"


def dp_schedule(slots):
    data = sorted(slots, key=lambda slot: slot[1])
    ends = [slot[1] for slot in data]
    previous = [bisect_right(ends, slot[0], 0, i)
                for i, slot in enumerate(data)]
    best = [0] * (len(data) + 1)
    for i, (_, _, weight) in enumerate(data, 1):
        best[i] = max(best[i - 1], weight + best[previous[i - 1]])
    chosen = []
    i = len(data)
    while i:
        if data[i - 1][2] + best[previous[i - 1]] > best[i - 1]:
            chosen.append(data[i - 1])
            i = previous[i - 1]
        else:
            i -= 1
    return best[-1], chosen[::-1]


def greedy_schedule(slots, key):
    chosen = []
    for slot in sorted(slots, key=key):
        if all(slot[1] <= a or slot[0] >= b for a, b, _ in chosen):
            chosen.append(slot)
    return sorted(chosen)


def earliest_finish(slots):
    chosen = []
    last_end = -1
    for slot in sorted(slots, key=lambda x: x[1]):
        if slot[0] >= last_end:
            chosen.append(slot)
            last_end = slot[1]
    return chosen


def print_schedule(label, slots):
    print(label, len(slots), "appointments")
    print(", ".join(f"{fmt(a)}-{fmt(b)}" for a, b, _ in slots))


def main():
    raw = [("09:00", "12:00"), ("09:00", "10:00"), ("10:00", "11:30"),
           ("09:30", "10:30"), ("10:30", "11:00"), ("11:00", "12:00"),
           ("11:30", "13:00"), ("12:00", "13:00"), ("12:00", "12:30"),
           ("09:45", "11:15")]
    slots = [(to_minutes(a), to_minutes(b), 1) for a, b in raw]
    count, selected = dp_schedule(slots)
    print("DP maximum:", count)
    print_schedule("DP", selected)
    print_schedule("Earliest finish", earliest_finish(slots))
    print_schedule("Earliest start", greedy_schedule(slots, lambda x: x[0]))
    print_schedule("Shortest duration", greedy_schedule(slots, lambda x: x[1] - x[0]))
    counterexample = [(0, 4, 1), (4, 8, 1), (3, 5, 1)]
    print("Shortest-duration counterexample: DP",
          dp_schedule(counterexample)[0], "vs greedy",
          len(greedy_schedule(counterexample, lambda x: x[1] - x[0])))
    weighted = [(540, 660, 5), (570, 600, 1), (600, 630, 1), (630, 660, 1)]
    print("Weighted DP:", dp_schedule(weighted)[0])
    print("Weighted earliest finish:", sum(x[2] for x in earliest_finish(weighted)))
    print("DP O(n log n), O(n) space; earliest finish also optimal for count.")
    print("Earliest finish O(n log n); other greedy checks O(n^2).")


if __name__ == "__main__":
    main()
