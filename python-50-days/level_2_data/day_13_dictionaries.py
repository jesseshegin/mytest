"""
Day 13 - Dictionaries
You will learn: storing values under keys, looping, counting.
"""

phone_book = {"Asha": "555-1111", "Ben": "555-2222"}

print(phone_book["Asha"])
phone_book["Chen"] = "555-3333"      # add
phone_book["Ben"] = "555-9999"       # update
del phone_book["Asha"]               # delete

# phone_book["Zoe"] would raise a KeyError. get() is the safe way.
print(phone_book.get("Zoe"))                 # None
print(phone_book.get("Zoe", "not found"))    # your own default

for name, number in phone_book.items():
    print(f"{name}: {number}")

print("Ben" in phone_book)           # checks the keys
print(list(phone_book.keys()), list(phone_book.values()))

# A very common pattern: counting things.
counts = {}
for letter in "mississippi":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)

# YOUR TURN
# 1. Make a dictionary of 3 countries and their capitals; print each pair.
# 2. Find the letter with the highest count in "mississippi".
# 3. Swap keys and values in your countries dictionary.
