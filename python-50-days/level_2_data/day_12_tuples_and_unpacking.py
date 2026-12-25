"""
Day 12 - Tuples and unpacking
You will learn: fixed groups of values, unpacking, zip().
"""

# A tuple is like a list that cannot be changed.
point = (3, 7)
print(point[0], point[1])

try:
    point[0] = 10
except TypeError as error:      # day 18 explains try / except
    print("Tuples cannot change:", error)

# Unpacking gives each value its own name.
x, y = point
print(f"x={x}, y={y}")

# Swapping two variables needs no temporary variable.
a, b = 1, 2
a, b = b, a
print(a, b)

# * collects everything that is left over.
first, *middle, last = [10, 20, 30, 40, 50]
print(first, middle, last)

# zip pairs up items from several lists.
names = ["Asha", "Ben", "Chen"]
ages = [25, 31, 28]
for name, age in zip(names, ages):
    print(f"{name} is {age}")

# Use a tuple for a fixed record (a point, a date, a colour).
# Use a list for a collection that grows and shrinks.

# YOUR TURN
# 1. Unpack (255, 128, 0) into red, green, blue.
# 2. zip three lists together: name, age, city.
# 3. Write a function that returns (sum, average) and unpack the result.
