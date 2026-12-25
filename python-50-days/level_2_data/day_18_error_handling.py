"""
Day 18 - Error handling
You will learn: try / except / else / finally, and raising errors.
"""


def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "cannot divide by zero"
    except TypeError as error:
        return f"wrong type: {error}"
    else:                       # runs only if nothing went wrong
        return result
    finally:                    # always runs; used for cleaning up
        print(f"[tried {a!r} / {b!r}]")


print(safe_divide(10, 4))
print(safe_divide(10, 0))
print(safe_divide(10, "2"))


def set_age(age):
    """Use raise to report a problem to whoever called you."""
    if age < 0:
        raise ValueError(f"age cannot be negative, got {age}")
    return age


try:
    set_age(-5)
except ValueError as error:
    print("Error:", error)


def to_int(text, default=0):
    try:
        return int(text)
    except ValueError:
        return default


print([to_int(value) for value in ["10", "abc", "-3", ""]])

# Catch only errors you expect. A bare "except:" hides real bugs.

# YOUR TURN
# 1. Fix the game from day 7 so typing letters does not crash it.
# 2. Handle KeyError when looking up a missing dictionary key.
# 3. Write check_password(p) that raises ValueError if p is under 8 letters.
