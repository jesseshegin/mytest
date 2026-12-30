"""
Day 1 - Hello, World!
You will learn: print(), comments, and how Python runs a file top to bottom.
"""

# A line starting with # is a comment. Python ignores it; it is for humans.
print("Hello, World!")

# print() can take several values. It puts a space between them.
print("I", "am", "learning", "Python")

# sep changes what goes between values, end changes what goes after the last one.
print("2026", "01", "31", sep="-")
print("Loading", end="...")
print("done!")

# Triple quotes let text span several lines.
print("""
  /\\_/\\
 ( o.o )   Python runs line by line,
  > ^ <    from top to bottom.
""")

# YOUR TURN
# 1. Print your own name and your favourite food on one line.
print("Jesse Pappadam")

# 2. Print the words a, b, c separated by " -> ".
print("a","b","c",sep=" -> ")
# 3. Delete a closing quote, run the file, and read the error message.
#print("""i deleted a closing quote"") gives SyntaxError: unterminated triple-quoted string literal (detected at line 31)