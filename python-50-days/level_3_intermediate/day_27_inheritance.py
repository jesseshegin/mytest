"""
Day 27 - Inheritance and polymorphism
You will learn: building on a class, super(), abstract classes.
"""

import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """An abstract class: it sets the rules but cannot be created itself."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        """Every shape must provide its own version."""

    def describe(self):
        return f"{self.name} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width, height, name="Rectangle"):
        super().__init__(name)         # let the parent do its part
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side, name="Square")


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Polymorphism: one loop works for every kind of shape.
for shape in [Rectangle(3, 4), Square(5), Circle(2)]:
    print(shape.describe())

print(isinstance(Square(1), Rectangle), issubclass(Circle, Rectangle))

try:
    Shape("mystery")
except TypeError as error:
    print("Error:", error)

# Use inheritance for "is a" (a square is a rectangle). For "has a"
# (a car has an engine), store one object inside another instead.

# YOUR TURN
# 1. Add a Triangle class.
# 2. Build Employee -> Manager, where a manager also has a team list.
# 3. Write a function that returns the largest shape in a list.
