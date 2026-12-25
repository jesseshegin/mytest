"""
Day 6 - Making decisions
You will learn: if / elif / else, comparisons, and / or / not.
"""

score = 82

# Python checks from the top and runs only the FIRST block that is true.
# The indentation (4 spaces) shows which lines belong to each block.
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "F"
print(f"Score {score} -> grade {grade}")

# Comparisons: ==  !=  <  >  <=  >=   (= stores a value, == compares)
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("Welcome in!")
if age < 13 or age > 65:
    print("You get a discount.")
if not has_ticket:
    print("Please buy a ticket.")

# Example: leap years.
year = 2028
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(f"{year} leap year? {is_leap}")

# A short if/else can fit on one line.
number = 7
kind = "even" if number % 2 == 0 else "odd"
print(f"{number} is {kind}")

# YOUR TURN
# 1. Print whether a number is positive, negative or zero.
# 2. Print the largest of three numbers without using max().
# 3. Check the years 1900 and 2000. Why are the answers different?
