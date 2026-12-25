"""
Day 46 - Descriptors and attribute access
You will learn: how @property works inside, reusable validation, __getattr__.
"""


class Validated:
    """A descriptor: an object that controls an attribute of another class."""

    def __set_name__(self, owner, name):     # Python tells us our name
        self.name = name
        self.storage = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:                 # accessed on the class itself
            return self
        return getattr(instance, self.storage)

    def __set__(self, instance, value):
        self.validate(value)
        setattr(instance, self.storage, value)

    def validate(self, value):
        raise NotImplementedError


class Number(Validated):
    def __init__(self, minimum=None, maximum=None):
        self.minimum, self.maximum = minimum, maximum

    def validate(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError(f"{self.name} must be a number, got {value!r}")
        if self.minimum is not None and value < self.minimum:
            raise ValueError(f"{self.name} must be at least {self.minimum}")
        if self.maximum is not None and value > self.maximum:
            raise ValueError(f"{self.name} must be at most {self.maximum}")


class Text(Validated):
    def validate(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{self.name} must be non-empty text")


class Product:
    name = Text()                            # rules are declared once ...
    price = Number(minimum=0)
    discount = Number(minimum=0, maximum=100)

    def __init__(self, name, price, discount=0):
        self.name = name                     # ... and checked on every change
        self.price = price
        self.discount = discount


laptop = Product("Laptop", 900)
for attribute, value in [("price", 850), ("price", -5), ("name", ""), ("discount", 150)]:
    try:
        setattr(laptop, attribute, value)
        print(f"{attribute} = {value!r} ok")
    except ValueError as error:
        print(f"{attribute} = {value!r} rejected: {error}")


class lazy:
    """Works out a value on first use, then stores it on the object."""

    def __init__(self, function):
        self.function = function

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        value = self.function(instance)
        # No __set__ here, so next time Python finds this value first.
        instance.__dict__[self.name] = value
        return value


class Report:
    @lazy
    def data(self):
        print("(slow calculation)")
        return [1, 2, 3]


report = Report()
print(report.data, report.data)              # calculated only once


class Config:
    """__getattr__ runs only when normal lookup finds nothing."""

    def __init__(self, **values):
        self._values = values

    def __getattr__(self, name):
        if name.startswith("_") or name not in self._values:
            raise AttributeError(name)
        return self._values[name]


print(Config(host="localhost", port=8080).port)

# YOUR TURN
# 1. Write a OneOf("small", "large") validator.
# 2. The standard library has lazy built in: try functools.cached_property.
# 3. Write your own version of @property with only __get__.
