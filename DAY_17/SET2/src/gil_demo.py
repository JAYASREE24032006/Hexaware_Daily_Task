from time import sleep, perf_counter
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


def io_task(task_id):
    sleep(0.25)
    return task_id


def cpu_task(n):
    return sum(i * i for i in range(n))


def run_sequential(func, values):
    start = perf_counter()
    result = [func(value) for value in values]
    return perf_counter() - start, result


def run_pool(executor, func, values):
    start = perf_counter()
    with executor(max_workers=4) as pool:
        result = list(pool.map(func, values))
    return perf_counter() - start, result


def run_thread_pool(func, values):
    return run_pool(ThreadPoolExecutor, func, values)


def run_process_pool(func, values):
    return run_pool(ProcessPoolExecutor, func, values)
