def best_average_window(counts, size):
    if not 0 < size <= len(counts):
        return None
    total = sum(counts[i] for i in range(size))
    best, start = total, 0
    for i in range(size, len(counts)):
        total += counts[i] - counts[i - size]
        if total > best:
            best = total
            start = i - size + 1
    return start, best / size


def main():
    parcels = [120, 95, 80, 70, 65, 110, 240, 410, 560, 620, 580, 540,
               600, 570, 520, 530, 610, 690, 720, 650, 480, 320, 210, 150]
    start, average = best_average_window(parcels, 4)
    print("Hourly counts:", parcels)
    print(f"Best 4-hour interval: {start:02d}:00 to {start + 4:02d}:00")
    print("Counts:", parcels[start:start + 4])
    print(f"Average parcels per hour: {average:.2f}")
    brute = max(sum(parcels[i:i + 4]) / 4 for i in range(len(parcels) - 3))
    print("Matches brute force:", average == brute)
    print("Invalid window:", best_average_window(parcels, 25))
    print("O(n) time; O(1) auxiliary space.")


if __name__ == "__main__":
    main()
