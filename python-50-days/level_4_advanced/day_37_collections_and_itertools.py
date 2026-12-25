"""
Day 37 - collections and itertools
You will learn: ready-made tools that replace a lot of hand-written code.
"""

from collections import Counter, defaultdict, deque, namedtuple
from functools import reduce
from itertools import accumulate, chain, combinations, groupby, product

# Counter: the counting pattern from day 13, built in.
votes = Counter(["red", "blue", "red", "green", "red", "blue"])
print(votes.most_common(2), votes["purple"])
print(Counter("listen") == Counter("silent"))    # anagram check

# defaultdict: creates a missing value for you.
by_first_letter = defaultdict(list)
for word in ["apple", "avocado", "banana", "blueberry"]:
    by_first_letter[word[0]].append(word)
print(dict(by_first_letter))

# deque: fast at both ends, and it can have a maximum length.
last_three = deque(maxlen=3)
for page in ["home", "news", "sport", "weather"]:
    last_three.append(page)
print(list(last_three))

# namedtuple: a tuple whose fields have names.
Point = namedtuple("Point", "x y")
print(Point(1, 2).x, Point(1, 2))

# itertools: building blocks for loops.
print(list(combinations("ABC", 2)))              # every pair
print(list(product([0, 1], repeat=2)))           # nested loops in one line
print(list(chain([1, 2], [3], [4, 5])))
print(list(accumulate([100, -30, 50, -20])))     # running balance

# groupby groups NEIGHBOURING items, so sort by the same key first.
words = sorted(["kiwi", "fig", "plum", "date", "pear", "nut"], key=len)
for length, group in groupby(words, key=len):
    print(length, list(group))

print(reduce(lambda a, b: a * b, [1, 2, 3, 4]))  # combine into one value

# YOUR TURN
# 1. Redo the word count from day 17 with Counter.
# 2. Find every pair in [1, 4, 6, 9] that adds up to 10.
# 3. Compress "aaabbc" to "a3b2c1" with groupby.
