from concurrent.futures import ThreadPoolExecutor
from time import perf_counter


def compare_loading(repo):
    ids = list(range(101, 151))
    start = perf_counter()
    sequential = [repo.get_feedback_by_learner(i) for i in ids]
    sequential_time = perf_counter() - start
    start = perf_counter()
    with ThreadPoolExecutor(max_workers=10) as pool:
        concurrent = list(pool.map(repo.get_feedback_by_learner, ids))
    concurrent_time = perf_counter() - start
    print("Learners loaded:", len(concurrent))
    print(f"Sequential: {sequential_time:.4f}s")
    print(f"Concurrent: {concurrent_time:.4f}s")
    print(f"Speedup: {sequential_time / concurrent_time:.2f}x")
    print("Same document counts:",
          list(map(len, sequential)) == list(map(len, concurrent)))
