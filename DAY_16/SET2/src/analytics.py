from itertools import groupby, chain, islice
from collections import defaultdict
from functools import reduce
from src.log_reader import read_logs


def combine_logs():
    return chain(read_logs("data/server.log"),
                 read_logs("data/server2.log"))


def get_errors(logs):
    return [log for log in logs if log["level"] == "ERROR"]


def errors_per_hour(errors):
    hour = lambda log: log["timestamp"][:13]
    return {key: sum(1 for _ in group)
            for key, group in groupby(sorted(errors, key=hour), key=hour)}


def first_ten_errors(errors):
    return list(islice(errors, 10))


def group_errors_by_service(errors):
    grouped = defaultdict(list)
    for log in errors:
        grouped[log["service"]].append(log["response_time"])
    return grouped


def average_response_time(grouped):
    return {service: sum(times) / len(times)
            for service, times in sorted(grouped.items()) if times}


def maximum_using_reduce(logs):
    times = (log["response_time"] for log in logs)
    return reduce(lambda a, b: max(a, b), times, 0)


def maximum_using_max(logs):
    return max((log["response_time"] for log in logs), default=0)
