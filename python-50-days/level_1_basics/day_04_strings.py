"""
Day 4 - Strings
You will learn: indexing, slicing, and the most useful string methods.
"""

text = "Python is fun"

# Each character has a position (index), starting at 0.
print(text[0])       # P
print(text[-1])      # n  (negative numbers count from the end)

# A slice is text[start:stop]. The stop position is not included.
print(text[0:6])     # Python
print(text[10:])     # fun
print(text[::-1])    # nuf si nohtyP  (step -1 reverses it)

print(len(text))     # 13 characters

# Methods return a NEW string. The original never changes.
print(text.upper())
print(text.replace("fun", "powerful"))
print(text.split())              # ['Python', 'is', 'fun']
print("-".join(["a", "b", "c"])) # a-b-c
print("   spaces   ".strip())
print("is" in text)              # True

# Example: is a word a palindrome (the same backwards)?
word = "Level"
cleaned = word.lower()
print(f"Is {word} a palindrome? {cleaned == cleaned[::-1]}")

# YOUR TURN
# 1. Print the last three characters of your name.
name="Jesse Shegin"
print(name[9:])
# 2. Count the letter "a" in "banana" (hint: the count method).
print('The number of times letter "a" occurs in "banana" is',"banana".count("a"))
# 3. Turn "john smith" into "John Smith" with one method.
print("john smith".title())