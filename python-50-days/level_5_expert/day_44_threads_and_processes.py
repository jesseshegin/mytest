"""
Day 44 - Threads and processes
You will learn: doing several things at once, and avoiding race conditions.

  Waiting (network, disk)  -> threads
  Heavy calculation        -> processes. In standard Python, the GIL lets
                              only one thread run Python code at a time.
"""

import os
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


def download(page):
    time.sleep(0.3)                      # pretend to wait for a server
    return f"page {page}"


def count_primes(limit):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1))
               for n in range(2, limit))


class Counter:
    """count += 1 is read, add, write. A lock keeps the steps together."""

    def __init__(self):
        self.count = 0
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:
            self.count += 1


def timed(label, function):
    start = time.perf_counter()
    result = function()
    print(f"{label:<22}{time.perf_counter() - start:.2f} s")
    return result


def with_threads():
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = [pool.submit(download, page) for page in range(5)]
        return [future.result() for future in as_completed(futures)]


def with_processes(limits):
    with ProcessPoolExecutor() as pool:
        return list(pool.map(count_primes, limits))


# This check is REQUIRED with processes: each one imports this file again.
if __name__ == "__main__":
    timed("5 downloads, in turn", lambda: [download(p) for p in range(5)])
    timed("5 downloads, threads", with_threads)

    limits = [150_000] * 4
    timed("primes, one process", lambda: [count_primes(n) for n in limits])
    timed(f"primes, {os.cpu_count()} CPU core(s)", lambda: with_processes(limits))

    counter = Counter()
    threads = [
        threading.Thread(target=lambda: [counter.increment() for _ in range(10_000)])
        for _ in range(4)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()                    # wait until it has finished
    print("Counter:", counter.count)     # always exactly 40000

# YOUR TURN
# 1. Run count_primes with threads. Is it any faster? Why not?
# 2. Make one download raise an error. Where does the error show up?
# 3. Build a producer and a consumer thread that share a queue.Queue.
