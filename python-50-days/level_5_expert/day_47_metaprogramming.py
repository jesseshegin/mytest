"""
Day 47 - Metaprogramming
You will learn: classes that create or adjust other classes.
This is how frameworks such as Django feel like magic.
"""

import inspect


# 1. __init_subclass__: react whenever someone inherits from you.
class Exporter:
    registry = {}

    def __init_subclass__(cls, /, format, **kwargs):
        super().__init_subclass__(**kwargs)
        Exporter.registry[format] = cls      # plugins register themselves

    @classmethod
    def create(cls, format):
        return cls.registry[format]()


class CsvExporter(Exporter, format="csv"):
    def export(self, row):
        return ",".join(map(str, row.values()))


class TextExporter(Exporter, format="text"):
    def export(self, row):
        return " ".join(f"{key}={value}" for key, value in row.items())


for name in Exporter.registry:
    print(name, "->", Exporter.create(name).export({"id": 1, "name": "Asha"}))

# 2. type() with three arguments creates a class while the program runs.
Robot = type("Robot", (), {"greet": lambda self: "beep", "legs": 2})
print(Robot().greet(), Robot.legs)


# 3. A metaclass is the class of a class. This one builds a tiny ORM.
class Column:
    def __init__(self, sql_type):
        self.sql_type = sql_type


class ModelMeta(type):
    def __new__(mcs, name, bases, namespace):
        columns = {key: value for key, value in namespace.items()
                   if isinstance(value, Column)}
        for key in columns:
            del namespace[key]
        cls = super().__new__(mcs, name, bases, namespace)
        cls.columns = columns
        return cls


class Model(metaclass=ModelMeta):
    def __init__(self, **values):
        unknown = values.keys() - self.columns.keys()
        if unknown:
            raise TypeError(f"unknown columns: {sorted(unknown)}")
        for column in self.columns:
            setattr(self, column, values.get(column))

    @classmethod
    def create_sql(cls):
        body = ", ".join(f"{k} {v.sql_type}" for k, v in cls.columns.items())
        return f"CREATE TABLE {cls.__name__.lower()} ({body})"


class User(Model):
    name = Column("TEXT")
    age = Column("INTEGER")


print(User.create_sql())
print(vars(User(name="Asha", age=25)))
try:
    User(email="x")
except TypeError as error:
    print("Error:", error)

# 4. inspect lets a program examine itself.
print(inspect.signature(Exporter.create), inspect.isclass(User))

# Prefer the simplest tool that works: function -> decorator ->
# __init_subclass__ -> metaclass. You will rarely need the last one.

# YOUR TURN
# 1. Add a JSON exporter without touching the Exporter class.
# 2. Add insert_sql() to Model that returns a safe INSERT with ? marks.
# 3. Write a class decorator that adds a __repr__ to any class.
