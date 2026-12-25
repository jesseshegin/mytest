"""
Day 35 - Type hints
You will learn: documenting types so that tools can find bugs for you.

Python does not enforce hints when running. A checker does:
    pip install mypy
    mypy day_35_type_hints.py
"""

from collections.abc import Callable, Iterable
from typing import Generic, Protocol, TypeVar

T = TypeVar("T")


def average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def find_user(user_id: int) -> str | None:
    """str | None warns the caller that there may be no result."""
    return {1: "Asha", 2: "Ben"}.get(user_id)


def apply_all(value: int, functions: Iterable[Callable[[int], int]]) -> int:
    for function in functions:
        value = function(value)
    return value


class Stack(Generic[T]):
    """T is a placeholder: Stack[int] holds ints, Stack[str] holds strings."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()


class Notifier(Protocol):
    """Anything with a matching send() counts. No inheritance needed."""

    def send(self, message: str) -> str: ...


class Email:
    def send(self, message: str) -> str:
        return f"email: {message}"


class Sms:
    def send(self, message: str) -> str:
        return f"sms: {message[:10]}"


def alert(notifier: Notifier, message: str) -> None:
    print(notifier.send(message))


print(average([1, 2, 3.5]))
user = find_user(9)
print(user.upper() if user is not None else "no such user")
print(apply_all(3, [lambda x: x + 1, lambda x: x * 10]))

stack: Stack[int] = Stack()
stack.push(1)
stack.push(2)
print(stack.pop())

for channel in (Email(), Sms()):
    alert(channel, "Server is down")

# YOUR TURN
# 1. Install mypy, then add average("abc") and see what it reports.
# 2. Add type hints to your bank project from day 30.
# 3. Write first(items: list[T]) -> T | None.
