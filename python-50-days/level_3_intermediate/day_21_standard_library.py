"""
Day 21 - Modules and the standard library
You will learn: import, and useful modules that come with Python.
"""

import math
import random
import statistics
from datetime import date, timedelta      # import only what you need

print(math.sqrt(144), math.pi, math.ceil(4.1), math.gcd(12, 18))

# random: a seed makes the "random" results repeatable, handy for testing.
random.seed(42)
print(random.randint(1, 6), random.choice(["heads", "tails"]))
cards = ["A", "K", "Q", "J"]
random.shuffle(cards)
print(cards)

data = [12, 15, 11, 15, 90]
print("mean", statistics.mean(data), "median", statistics.median(data))

# datetime does calendar math for you.
today = date.today()
print("Today:", today.strftime("%d %B %Y"))
print("In 50 days:", today + timedelta(days=50))
new_year = date(today.year + 1, 1, 1)
print("Days until new year:", (new_year - today).days)

# You can also import your own files: if helpers.py is in the same folder,
# "import helpers" lets you call helpers.some_function().

# Find out what a module offers with dir(math) and help(math.sqrt).

# YOUR TURN
# 1. Print the weekday you were born on (strftime with "%A").
# 2. Simulate rolling two dice 1000 times. How often is the sum 7?
# 3. Generate a random 12-character password (see the secrets module).
