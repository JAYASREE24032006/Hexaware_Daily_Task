def build_lookup(scans):
    lookup = {}
    for tracking, hub in scans:
        counts = lookup.setdefault(tracking, {})
        counts[hub] = counts.get(hub, 0) + 1
    return lookup


def repeated_scans(lookup):
    return [(tracking, hub, count)
            for tracking, hubs in lookup.items()
            for hub, count in hubs.items() if count > 1]


def main():
    scans = [("TRK1001", "MUM"), ("TRK1002", "MUM"), ("TRK1001", "DEL"),
             ("TRK1003", "BLR"), ("TRK1002", "MUM"), ("TRK1004", "CHE"),
             ("TRK1003", "HYD"), ("TRK1003", "BLR"), ("TRK1001", "DEL")]
    lookup = build_lookup(scans)
    print("Scans:", len(scans))
    print("Tracked parcels:", len(lookup))
    print("TRK1003:", lookup.get("TRK1003"))
    print("Duplicate scans:")
    for tracking, hub, count in repeated_scans(lookup):
        print(tracking, hub, count, "scans")
    print("Unknown:", lookup.get("TRK9999", "Not found"))
    print("Empty:", repeated_scans(build_lookup([])))
    print("Average O(n) processing, O(n) storage, O(1) key lookup.")


if __name__ == "__main__":
    main()
