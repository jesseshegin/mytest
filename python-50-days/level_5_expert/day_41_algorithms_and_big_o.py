"""
Day 41 - Algorithms and Big O
You will learn: how run time grows with input size, searching and sorting.

  O(1) constant   O(log n) halving   O(n) one loop
  O(n log n) good sorting            O(n^2) loop inside a loop
"""

import random
import time


def linear_search(items, target):               # O(n)
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binary_search(items, target):               # O(log n), needs sorted items
    low, high = 0, len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1                    # throw away the lower half
        else:
            high = middle - 1                   # throw away the upper half
    return -1


def bubble_sort(items):                         # O(n^2)
    items = items.copy()
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return items


def merge_sort(items):                          # O(n log n)
    if len(items) <= 1:
        return items
    middle = len(items) // 2
    left, right = merge_sort(items[:middle]), merge_sort(items[middle:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def measure(label, function, *args):
    start = time.perf_counter()
    result = function(*args)
    print(f"{label:<16}{(time.perf_counter() - start) * 1000:>10.3f} ms")
    return result


numbers = list(range(1_000_000))
assert measure("linear search", linear_search, numbers, 999_999) == 999_999
assert measure("binary search", binary_search, numbers, 999_999) == 999_999

shuffled = random.sample(range(10_000), 2_000)
assert measure("bubble sort", bubble_sort, shuffled) == sorted(shuffled)
assert measure("merge sort", merge_sort, shuffled) == sorted(shuffled)
measure("built-in sorted", sorted, shuffled)    # in real code, use this one

# YOUR TURN
# 1. Double the list size. How does each sort time change?
# 2. Write quicksort: pick a pivot, split into smaller and larger, recurse.
# 3. Two Sum: find two numbers that add up to a target in O(n), using a dict.
