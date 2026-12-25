"""
Day 23 - Functions as values
You will learn: passing functions around, lambda, sorting by key, closures.
"""

products = [
    {"name": "Laptop", "price": 900, "rating": 4.5},
    {"name": "Mouse", "price": 25, "rating": 4.7},
    {"name": "Monitor", "price": 300, "rating": 4.5},
]

# A lambda is a small function without a name: lambda inputs: result
cheapest_first = sorted(products, key=lambda p: p["price"])
print([p["name"] for p in cheapest_first])

# Sort by rating (high to low), and break ties by price (low to high).
best_first = sorted(products, key=lambda p: (-p["rating"], p["price"]))
print([p["name"] for p in best_first])

# map applies a function to every item; filter keeps items that pass a test.
prices = [p["price"] for p in products]
print(list(map(lambda x: x * 2, prices)))
print(list(filter(lambda x: x > 100, prices)))
print(any(x > 800 for x in prices), all(x > 10 for x in prices))

# Functions can be stored in a dictionary.
operations = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
}
print(operations["*"](6, 7))


# A closure: the inner function remembers "factor" after the outer one ends.
def multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply


double, triple = multiplier(2), multiplier(3)
print(double(10), triple(10))

# YOUR TURN
# 1. Sort a list of words by length, then alphabetically.
# 2. Rewrite the map and filter lines as comprehensions.
# 3. Write make_counter() whose result returns 1, 2, 3 ... on each call.
#    (hint: the nonlocal keyword)
