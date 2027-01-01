"""
Day 5 - User input
You will learn: input(), and converting what the user types.
"""

name = input("What is your name? ")
print(f"Nice to meet you, {name}!")

# input() ALWAYS returns text, so convert it before doing math.
birth_year = int(input("Which year were you born? "))
current_year = int(input("Which year is it now? "))

age = current_year - birth_year
print(f"{name}, you turn {age} this year.")
print(f"You will turn 100 in {birth_year + 100}.")

# YOUR TURN
# 1. Ask for two numbers and print their sum.
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print(f"The sum is: {num1 + num2}")
# 2. Ask for a price and a quantity, then print the total cost.
price = float(input("Enter the price per item: "))
quantity = int(input("Enter the quantity: "))
print(f"The total cost is: {price * quantity:.2f} rupees")
# 3. Type letters instead of a year. Day 18 shows how to handle that error.
year=int(input("Enter a year: "))
#when i typed letter instead of a year, I got this error:
#ValueError: invalid literal for int() with base 10: 'abc'