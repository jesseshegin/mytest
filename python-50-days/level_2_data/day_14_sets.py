"""
Day 14 - Sets
You will learn: unique items, and comparing groups.
"""

# A set removes duplicates and has no order.
visitors = ["asha", "ben", "asha", "chen", "ben"]
unique = set(visitors)
print(sorted(unique), len(unique))

unique.add("dina")
unique.discard("ben")
print(sorted(unique))

python_class = {"Asha", "Ben", "Chen"}
music_class = {"Chen", "Dina", "Asha"}

print("both   :", sorted(python_class & music_class))   # intersection
print("either :", sorted(python_class | music_class))   # union
print("only py:", sorted(python_class - music_class))   # difference
print("not both:", sorted(python_class ^ music_class))  # symmetric difference

# Checking "x in ..." is much faster for a big set than for a big list.
banned_words = {"spam", "scam"}
message = "this is not spam"
print("Blocked!" if banned_words & set(message.split()) else "OK")

# Note: {} is an empty dictionary. An empty set is set().

# YOUR TURN
# 1. Find the letters shared by "python" and "typhoon".
# 2. Check whether a list contains any duplicates, in one line.
# 3. Is {1, 2} a subset of {1, 2, 3}? Try the <= operator.
