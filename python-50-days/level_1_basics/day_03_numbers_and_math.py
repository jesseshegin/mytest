"""
Day 3 - Numbers and math
You will learn: arithmetic operators, order of operations, rounding.
"""

a = 17
b = 5

print("add          ", a + b)
print("subtract     ", a - b)
print("multiply     ", a * b)
print("divide       ", a / b)     # always gives a float: 3.4
print("floor divide ", a // b)    # rounds down to a whole number: 3
print("remainder    ", a % b)     # what is left over: 2
print("power        ", a ** 2)    # 17 squared: 289

# Brackets decide what happens first.
print(2 + 3 * 4)      # 14
print((2 + 3) * 4)    # 20

# Example: split a restaurant bill.
bill = 1250.00
tip_percent = 10
people = 4

total = bill + bill * tip_percent / 100
each = total / people
print(f"Total with tip: {total:.2f}")   # :.2f shows two decimal places
print(f"Each person pays: {each:.2f}")

# Example: // and % work well together.
minutes = 135
print(f"{minutes} minutes = {minutes // 60} h {minutes % 60} min")

# YOUR TURN
# 1. Convert 30 degrees Celsius to Fahrenheit: F = C * 9 / 5 + 32.
c=30
f=c*9/5+32
print(f"{c} degree celcius is {f} farenheit")
# 2. Work out the area of a circle with radius 7 (use 3.14159).
r=7
a=3.14159*r**2
print(f"raidus of circle = {a:.2f}")
# 3. Convert 10000 seconds to hours, minutes and seconds.
seconds = 10000
print(f"{seconds} seconds = {seconds //(60*60)} h {seconds%3600//60} min {seconds%60} secs")