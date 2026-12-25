"""
Day 22 - Flexible function arguments
You will learn: *args, **kwargs, keyword-only arguments, a famous trap.
"""


def add_all(*numbers):
    """*numbers collects any number of arguments into a tuple."""
    return sum(numbers)


def describe(name, **details):
    """**details collects named arguments into a dictionary."""
    parts = [f"{key}={value}" for key, value in details.items()]
    return f"{name}: " + ", ".join(parts)


def resize(image, *, width, height):
    """Arguments after the lone * must be named by the caller."""
    return f"{image} -> {width}x{height}"


print(add_all(1, 2, 3), add_all())
print(describe("Asha", age=25, city="Pune"))
print(resize("cat.png", width=200, height=100))

# The stars also work the other way round: they unpack when calling.
numbers = [4, 5, 6]
size = {"width": 50, "height": 50}
print(add_all(*numbers))
print(resize("dog.png", **size))


# TRAP: a default value is created once, not on every call.
def bad_append(item, items=[]):
    items.append(item)
    return items


def good_append(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


print(bad_append(1), bad_append(2))     # both show [1, 2] - surprise!
print(good_append(1), good_append(2))   # [1] [2]

# YOUR TURN
# 1. Write average(*numbers) that also handles zero arguments.
# 2. Write make_tag("a", href="x.com") that returns '<a href="x.com">'.
# 3. Merge two dictionaries with {**first, **second}.
