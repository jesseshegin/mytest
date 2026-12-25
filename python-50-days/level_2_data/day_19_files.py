"""
Day 19 - Reading and writing files
You will learn: open(), the with statement, pathlib.
"""

from pathlib import Path

# __file__ is this script, so the diary is created right next to it.
diary = Path(__file__).parent / "diary.txt"

# "w" writes a new file (and ERASES an existing one).
# with closes the file for you, even if an error happens.
with open(diary, "w", encoding="utf-8") as file:
    file.write("Day 1: learned print\n")
    file.write("Day 2: learned variables\n")

# "a" appends to the end.
with open(diary, "a", encoding="utf-8") as file:
    file.write("Day 19: learned files\n")

# Read line by line. strip() removes the newline at the end.
with open(diary, encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())

# pathlib has shortcuts for small files.
content = diary.read_text(encoding="utf-8")
print("Characters:", len(content))
print("Exists?", diary.exists(), "| Name:", diary.name, "| Type:", diary.suffix)

try:
    open("missing_file.txt", encoding="utf-8")
except FileNotFoundError:
    print("That file does not exist.")

diary.unlink()   # delete the file; remove this line to keep and inspect it

# YOUR TURN
# 1. Write the numbers 1 to 10 to a file, one per line, then sum them back.
# 2. Count the lines in this very script (open __file__).
# 3. Copy a text file, turning everything into upper case.
