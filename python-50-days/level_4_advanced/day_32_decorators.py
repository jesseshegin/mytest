"""
Day 32 - Decorators
You will learn: adding behaviour to a function without changing its code.
"""

import functools
import time


def timer(function):
    """Takes a function and returns an improved version of it."""

    @functools.wraps(function)           # keep the original name and docstring
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{function.__name__} took {elapsed:.2f} ms")
        return result

    return wrapper


@timer                                    # same as: add_up = timer(add_up)
def add_up(limit):
    """Add the numbers below limit."""
    return sum(range(limit))


print(add_up(1_000_000))
print(add_up.__name__, "-", add_up.__doc__)


def retry(times, exceptions=(Exception,)):
    """A decorator WITH arguments needs one more layer."""

    def decorator(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except exceptions as error:
                    print(f"attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise
        return wrapper

    return decorator


calls = 0


@retry(times=3, exceptions=(ConnectionError,))
def unreliable_download():
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("network down")
    return "downloaded!"


print(unreliable_download())

# YOUR TURN
# 1. Write @shout, which turns a function's text result into upper case.
# 2. Write @memoize, your own version of lru_cache, using a dictionary.
# 3. Make retry wait longer after each failure: 1 s, 2 s, 4 s ...
