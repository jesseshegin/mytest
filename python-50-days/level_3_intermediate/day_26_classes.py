"""
Day 26 - Classes and objects
You will learn: class, __init__, self, methods, class attributes.
"""


class Dog:
    """A class is a blueprint. Each object built from it has its own data."""

    species = "Canis familiaris"       # shared by all dogs

    def __init__(self, name, age):     # runs when you create a dog
        self.name = name               # belongs to this one dog
        self.age = age
        self.tricks = []

    def learn(self, trick):            # self is the dog you called it on
        self.tricks.append(trick)

    def show_off(self):
        if not self.tricks:
            return f"{self.name} knows no tricks yet."
        return f"{self.name} can {' and '.join(self.tricks)}!"

    @classmethod
    def from_text(cls, text):
        """Another way to build a dog, from text such as 'Rex,3'."""
        name, age = text.split(",")
        return cls(name, int(age))

    @staticmethod
    def human_years(age):
        """A helper that needs neither the object nor the class."""
        return age * 7


rex = Dog("Rex", 3)
bella = Dog.from_text("Bella,5")

rex.learn("sit")
rex.learn("roll over")
print(rex.show_off())
print(bella.show_off())               # Bella has her own list of tricks
print(rex.species, Dog.human_years(rex.age))

# YOUR TURN
# 1. Write a Rectangle class with area() and perimeter().
# 2. Write a Playlist class with add(song), remove(song) and shuffle().
# 3. Move "self.tricks = []" to a class attribute "tricks = []".
#    What goes wrong, and why?
