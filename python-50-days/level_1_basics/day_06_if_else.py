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
n=int(input("Enter a number: "))
if n>0:
    print("positive")
elif n<0:
    print("negative")
else:
    print("zero")
# 2. Print the largest of three numbers without using max().
n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
n3=int(input("Enter the third number: "))
if n1>=n2 and n1>=n3:
    print(f"{n1} is the largest")
elif n2>=n1 and n2>=n3:
    print(f"{n2} is the largest")
else:
    print(f"{n3} is the largest")  
# 3. Check the years 1900 and 2000. Why are the answers different?
n=int(input("Enter a year: "))
y_n=(n%4==0 and n%100!=0) or n % 400==0
print(f"{n} leap year? {y_n}")
