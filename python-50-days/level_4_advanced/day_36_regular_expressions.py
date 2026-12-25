"""
Day 36 - Regular expressions
You will learn: finding, extracting and replacing text patterns.

Cheat sheet:
  \\d digit   \\w letter/digit/_   \\s space   .  any character
  +  one or more    *  zero or more    ?  optional    {4}  exactly four
  [abc] one of these    ^ start    $ end    ( ) capture a group
"""

import re

text = "Call 555-1234 or 555-9876. Mail asha@example.com or ben@test.org."

# Write patterns as raw strings, r"...", so backslashes stay as they are.
print(re.findall(r"\d{3}-\d{4}", text))
print(re.findall(r"[\w.]+@[\w.]+\.\w+", text))

# Named groups pull a match apart.
LOG_LINE = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<level>[A-Z]+) (?P<message>.+)"
)
match = LOG_LINE.search("2026-03-14 ERROR Disk is full")
if match:                       # search returns None if nothing matches
    print(match["date"], "|", match["level"], "|", match["message"])

# Replace, using \1 \2 \3 to reuse the captured groups.
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "Due 2026-03-14"))
print(re.sub(r"\d(?=\d{4})", "*", "Card 1234567812345678"))  # hide digits

# Split on any mix of commas, semicolons and spaces.
print(re.split(r"[,;\s]+", "red, green;blue   yellow"))

# Greedy matching takes as much as possible; adding ? takes as little.
html = "<b>one</b><b>two</b>"
print(re.findall(r"<b>.*</b>", html))
print(re.findall(r"<b>(.*?)</b>", html))


def is_strong(password):
    rules = [r".{8,}", r"[a-z]", r"[A-Z]", r"\d"]
    return all(re.search(rule, password) for rule in rules)


print(is_strong("hello"), is_strong("Hello2026"))

# YOUR TURN
# 1. Extract all hashtags from "Learning #python on #day36".
# 2. Match times such as 09:30 and 23:59, but not 25:99.
# 3. Turn "someVariableName" into "some_variable_name".
