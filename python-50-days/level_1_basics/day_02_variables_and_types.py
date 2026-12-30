"""
Day 2 - Variables and types
You will learn: storing values, the four basic types, f-strings, converting types.
"""

name = "Asha"        # str   - text
age = 25             # int   - whole number
height = 1.68        # float - decimal number
is_student = True    # bool  - True or False

# An f-string (note the f before the quote) puts values inside text.
print(f"{name} is {age} years old and {height} m tall.")
print(f"Student? {is_student}")

# type() tells you what kind of value a variable holds.
print(type(name), type(age), type(height), type(is_student))

# A variable can be given a new value at any time.
age = age + 1
print(f"Next year {name} will be {age}.")

# Text that looks like a number is still text until you convert it.
text_number = "10"
print(text_number + "5")        # joins text: 105
print(int(text_number) + 5)     # adds numbers: 15

# YOUR TURN
# 1. Create variables for your city and its temperature, then print a sentence.
city="THRISSUR"
temp=37
print(f"temperature in {city} is {temp} degree celcius")
# 2. Convert "3.14" to a float and multiply it by 2.
pi="3.14"
pi=float(pi)
result=pi*2
print(result)
# 3. What happens if you run int("hello")? Try it and read the error.
#print(int("hello")) gives ValueError: invalid literal for int() with base 10: 'hello'