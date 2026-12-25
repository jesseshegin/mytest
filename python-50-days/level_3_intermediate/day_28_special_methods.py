"""
Day 28 - Special ("dunder") methods
You will learn: making your objects work with +, ==, len(), print() and loops.
"""


class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):                 # used by print() and the debugger
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):            # v == w
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):                 # needed for sets and dict keys
        return hash((self.x, self.y))

    def __add__(self, other):           # v + w
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, number):          # v * 3
        return Vector(self.x * number, self.y * number)

    def __abs__(self):                  # abs(v)
        return (self.x ** 2 + self.y ** 2) ** 0.5


class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)       # _ means "internal, please don't touch"

    def __len__(self):                  # len(p)
        return len(self._songs)

    def __getitem__(self, index):       # p[0], and also enables for loops
        return self._songs[index]

    def __contains__(self, song):       # "x" in p
        return song in self._songs


v, w = Vector(3, 4), Vector(1, 1)
print(v + w, v * 2, abs(v), v == Vector(3, 4))
print(len({v, w, Vector(1, 1)}), "unique vectors")

playlist = Playlist("Imagine", "Hey Jude")
print(len(playlist), playlist[0], "Imagine" in playlist)
for song in playlist:
    print("Playing", song)

# YOUR TURN
# 1. Add __sub__ to Vector.
# 2. Make 2 * v work as well as v * 2 (hint: __rmul__).
# 3. Write a Money class that refuses to add two different currencies.
