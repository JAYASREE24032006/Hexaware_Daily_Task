def busiest_window(requests, length):
    if not 0 < length <= len(requests):
        return None
    current = sum(requests[i] for i in range(length))
    best, start = current, 0
    for i in range(length, len(requests)):
        current += requests[i] - requests[i - length]
        if current > best:
            best = current
            start = i - length + 1
    return start, best


def brute_force(data, length):
    if not 0 < length <= len(data):
        return None
    start = max(range(len(data) - length + 1),
                key=lambda i: sum(data[i:i + length]))
    return start, sum(data[start:start + length])


def format_minute(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def main():
    hourly_rates = [420, 380, 350, 310, 290, 340, 520, 880, 1250, 1480,
                    1390, 1320, 1410, 1350, 1290, 1330, 1480, 1620,
                    1710, 1560, 1180, 860, 640, 510]
    requests = [rate for rate in hourly_rates for _ in range(60)]
    length = 180
    start, total = busiest_window(requests, length)
    print("Minute readings:", len(requests))
    print("Busiest 3-hour interval:", format_minute(start), "to",
          format_minute(start + length))
    print("Total requests:", total)
    print(f"Average requests per minute: {total / length:.2f}")
    print("Matches brute force:", (start, total) == brute_force(requests, length))
    print("Sliding window O(n) time; O(1) extra space.")


if __name__ == "__main__":
    main()
