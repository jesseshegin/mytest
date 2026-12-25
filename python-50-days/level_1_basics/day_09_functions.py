"""
Day 9 - Functions
You will learn: def, parameters, return, default values, scope.
"""


def greet(name):
    """Return a greeting. (This text is called a docstring.)"""
    return f"Hello, {name}!"


def area_of_rectangle(width, height=1):
    """height has a default value, so it is optional."""
    return width * height


def min_and_max(numbers):
    """A function can return more than one value."""
    return min(numbers), max(numbers)


print(greet("Asha"))
print(area_of_rectangle(5, 3))
print(area_of_rectangle(5))                    # height uses its default, 1
print(area_of_rectangle(height=2, width=10))   # naming the arguments

smallest, largest = min_and_max([4, 9, 1, 7])
print(f"smallest={smallest}, largest={largest}")


# Scope: a variable created in a function exists only inside it.
def make_message():
    message = "I live inside the function"
    return message


print(make_message())
# print(message)   # remove the first # to see a NameError

# return hands a value back; print only shows it. A function without
# return gives back None.

# YOUR TURN
# 1. Write is_even(number) that returns True or False.
# 2. Write celsius_to_fahrenheit(c) and call it in a loop for 0, 10, ... 100.
# 3. Write count_vowels(text) using your loop from day 8.
