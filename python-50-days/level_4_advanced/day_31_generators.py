"""
Day 31 - Iterators and generators
You will learn: yield, lazy evaluation, processing data as a pipeline.
"""

import sys
from itertools import islice


def countdown(n):
    """yield hands out one value, then pauses here until the next request."""
    while n > 0:
        yield n
        n -= 1


counter = countdown(3)
print(next(counter), next(counter), next(counter))
print(list(countdown(5)))


def fibonacci():
    """An endless sequence is fine: values are made only when asked for."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print(list(islice(fibonacci(), 10)))

# A generator expression uses () and keeps almost nothing in memory.
as_list = [n * n for n in range(100_000)]
as_generator = (n * n for n in range(100_000))
print(sys.getsizeof(as_list), "bytes vs", sys.getsizeof(as_generator), "bytes")


# A pipeline: each step handles one line at a time, so this would also
# work on a log file far larger than your memory.
def read_lines():
    yield from ["INFO start", "ERROR disk full", "INFO ok", "ERROR no network"]


def only_errors(lines):
    for line in lines:
        if line.startswith("ERROR"):
            yield line


def messages(lines):
    for line in lines:
        yield line.split(" ", 1)[1]


for message in messages(only_errors(read_lines())):
    print("Problem:", message)

# A generator can be used only once.
print(sum(as_generator), sum(as_generator))    # the second sum is 0

# YOUR TURN
# 1. Write a generator of prime numbers and take the first 20.
# 2. Write batches(items, size) that yields lists of the given size.
# 3. Write a class with __iter__ and __next__ that behaves like countdown.
