"""
Day 11 - Lists
You will learn: creating, changing, sorting and copying lists.
"""

scores = [70, 95, 60]

scores.append(88)          # add to the end
scores.insert(0, 100)      # add at a position
scores[1] = 75             # replace an item
print(scores)              # [100, 75, 95, 60, 88]

scores.remove(60)          # remove by value
last = scores.pop()        # remove and return the last item
print(scores, "popped", last)

print(scores[0], scores[-1], scores[1:3])
print(len(scores), sum(scores), max(scores))
print(95 in scores)

# sorted() returns a new list; .sort() changes the list itself.
print(sorted(scores))
scores.sort(reverse=True)
print(scores)

# TRAP: = does not copy a list. Both names point to the same list.
original = [1, 2, 3]
same = original
real_copy = original.copy()
same.append(4)
print(original)     # [1, 2, 3, 4]  changed too!
print(real_copy)    # [1, 2, 3]     safe

# YOUR TURN
# 1. Compute the average of a list of numbers.
# 2. Write second_largest(numbers).
# 3. Remove duplicates from [1, 2, 2, 3, 1], keeping the order.
