"""
Day 29 - Recursion
You will learn: functions that call themselves, and caching results.
"""

from functools import lru_cache


# Every recursive function needs:
#   1. a base case that stops,  2. a step that makes the problem smaller.
def factorial(n):
    if n <= 1:                       # base case
        return 1
    return n * factorial(n - 1)      # smaller problem


def flatten(items):
    """Flatten lists nested to any depth. Hard with loops, easy here."""
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def permutations(text):
    """All orderings: pick each first letter, then arrange the rest."""
    if len(text) <= 1:
        return [text]
    return [text[i] + rest
            for i in range(len(text))
            for rest in permutations(text[:i] + text[i + 1:])]


@lru_cache(maxsize=None)             # remember answers already worked out
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def hanoi(disks, source="A", target="C", spare="B"):
    """Return the moves that solve the Tower of Hanoi puzzle."""
    if disks == 0:
        return []
    return (hanoi(disks - 1, source, spare, target)
            + [f"{source}->{target}"]
            + hanoi(disks - 1, spare, target, source))


print(factorial(5))
print(flatten([1, [2, [3, 4]], [[5]]]))
print(permutations("abc"))
print(fibonacci(80))
print(hanoi(3))

# YOUR TURN
# 1. Write sum_digits(1234) recursively (answer: 10).
# 2. Remove @lru_cache and try fibonacci(35). Why is it so slow?
# 3. Write a recursive function that lists all files in a folder tree.
