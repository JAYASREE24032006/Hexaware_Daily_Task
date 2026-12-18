import time
import tracemalloc
from src.log_reader import read_logs


def generate_large_log():
    with open("data/large_server.log", "w", encoding="utf-8") as file:
        for i in range(100000):
            level = "INFO" if i % 2 else "ERROR"
            file.write(f"2026-12-03 09:00:00,{level},Payment,500\n")


def using_loop(logs):
    errors = []
    for log in logs:
        if log["level"] == "ERROR":
            errors.append(log)
    return errors


def using_comprehension(logs):
    return [log for log in logs if log["level"] == "ERROR"]


def measure_performance(func):
    tracemalloc.start()
    start = time.perf_counter()
    try:
        errors = func(read_logs("data/large_server.log"))
        elapsed = time.perf_counter() - start
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    print(f"Total errors: {len(errors):,}")
    print(f"Execution time: {elapsed:.4f} seconds")
    print(f"Peak memory: {peak / 1024 ** 2:.2f} MiB")
    return len(errors)
