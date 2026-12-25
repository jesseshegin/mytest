"""
Day 15 - Comprehensions
You will learn: building lists, dictionaries and sets in one line.
"""

# The long way:
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)

# The short way: [expression for item in items]
print([n * n for n in range(1, 6)])

# Add a condition at the end to filter.
print([n for n in range(20) if n % 3 == 0])

# Use if/else at the front to choose a value.
print(["even" if n % 2 == 0 else "odd" for n in range(4)])

names = ["  asha ", "BEN", "chen"]
print([name.strip().title() for name in names])

# Dictionary and set comprehensions use curly brackets.
words = ["apple", "kiwi", "banana", "plum"]
print({word: len(word) for word in words})
print(sorted({len(word) for word in words}))

# Flatten a list of lists: read the loops from left to right.
grid = [[1, 2], [3, 4], [5, 6]]
print([value for row in grid for value in row])

# If a comprehension is hard to read, use a normal loop instead.

# YOUR TURN
# 1. Make a list of the squares of even numbers from 1 to 20.
# 2. Keep only words longer than 4 letters from a list.
# 3. Turn {"a": 1, "b": 2} into {1: "a", 2: "b"} with a comprehension.
