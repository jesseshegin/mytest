"""
Day 34 - Dataclasses, enums and pattern matching
You will learn: writing data-holding classes with very little code.
"""

from dataclasses import asdict, dataclass, field, replace
from enum import Enum


class Status(Enum):
    """An enum is a fixed set of choices, so typos become errors."""
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"


@dataclass(frozen=True)          # frozen: cannot be changed after creation
class Item:
    name: str
    price: float
    quantity: int = 1

    @property
    def total(self):
        return self.price * self.quantity


@dataclass                       # writes __init__, __repr__ and __eq__ for you
class Order:
    customer: str
    items: list[Item] = field(default_factory=list)   # a new list per order
    status: Status = Status.PENDING

    def __post_init__(self):     # runs after the generated __init__
        if not self.customer:
            raise ValueError("customer is required")

    @property
    def total(self):
        return sum(item.total for item in self.items)


order = Order("Asha", [Item("Pen", 1.5, 10), Item("Book", 12)])
print(order)
print("Total:", order.total)
print(Item("Pen", 1.5) == Item("Pen", 1.5))
print(replace(order.items[0], quantity=99))           # a changed copy
print(asdict(order)["items"][1])


def next_step(order):
    match order:                 # match compares structure (Python 3.10+)
        case Order(items=[]):
            return "Add some items first"
        case Order(status=Status.PENDING):
            return "Pack and ship it"
        case Order(status=Status.SHIPPED):
            return "Wait for delivery"
        case _:
            return "Nothing to do"


print(next_step(order))
order.status = Status("shipped")                      # look up by value
print(next_step(order))
print(next_step(Order("Ben")))

# YOUR TURN
# 1. Rewrite the student records from day 16 as a dataclass.
# 2. Add a CANCELLED status and handle it in next_step.
# 3. Use @dataclass(order=True) to make items sortable.
