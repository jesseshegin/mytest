"""
Day 8 - For loops
You will learn: looping over items, range(), nested loops, continue.
"""

# A for loop visits each item in turn.
for fruit in ["apple", "banana", "cherry"]:
    print(f"I like {fruit}")

# range(start, stop) counts up. The stop number is not included.
total = 0
for number in range(1, 11):
    total += number
print(f"1 + 2 + ... + 10 = {total}")

# enumerate gives you the position as well as the item.
for position, letter in enumerate("abc", start=1):
    print(position, letter)

# continue skips to the next round.
for number in range(10):
    if number % 2 == 0:
        continue
    print(number, end=" ")
print("<- odd numbers")

# A loop inside a loop: a multiplication table.
for row in range(1, 6):
    for column in range(1, 6):
        print(f"{row * column:4}", end="")   # :4 makes each number 4 wide
    print()

# A triangle.
for size in range(1, 6):
    print("*" * size)

# YOUR TURN
# 1. Print the 7 times table as "7 x 1 = 7", "7 x 2 = 14", ...
# 2. Count the vowels in a sentence.
# 3. Print the triangle upside down.
