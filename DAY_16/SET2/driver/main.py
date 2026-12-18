from src.analytics import (
    combine_logs, get_errors, errors_per_hour, first_ten_errors,
    group_errors_by_service, average_response_time,
    maximum_using_reduce, maximum_using_max
)
from src.comparison import (
    generate_large_log, using_loop, using_comprehension, measure_performance
)


def main():
    print("SET 2 - SERVER LOG ANALYTICS")
    logs = list(combine_logs())
    print("Valid records:", len(logs))
    print("First 3 records:")
    for log in logs[:3]:
        print(log["timestamp"], log["level"], log["service"],
              log["response_time"])

    errors = get_errors(logs)
    print("\nERRORS PER HOUR")
    for hour, count in errors_per_hour(errors).items():
        print(f"{hour}:00 - {count} errors")
    print("Total errors:", len(errors))
    print("\nFIRST 10 ERRORS")
    for log in first_ten_errors(errors):
        print(log["timestamp"], log["service"], log["response_time"])

    print("\nSERVICE ANALYSIS")
    grouped = group_errors_by_service(errors)
    for service, times in sorted(grouped.items()):
        print(f"{service}: {times}")
    print("Average response times:")
    for service, average in average_response_time(grouped).items():
        print(f"{service}: {average:.2f} ms")

    print("\nMAXIMUM RESPONSE TIME")
    a = maximum_using_reduce(logs)
    b = maximum_using_max(logs)
    print(f"reduce: {a} ms")
    print(f"max: {b} ms")
    print("Both results equal:", a == b)

    print("\nLOOP VS COMPREHENSION")
    generate_large_log()
    print("100,000 log records generated")
    print("Explicit loop")
    first = measure_performance(using_loop)
    print("List comprehension")
    second = measure_performance(using_comprehension)
    print("Both error counts equal:", first == second)


if __name__ == "__main__":
    main()
