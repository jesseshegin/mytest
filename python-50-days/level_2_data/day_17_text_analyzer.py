"""
Day 17 - Text analyzer
You will learn: cleaning text and finding the most common words.
"""

import string

TEXT = """
The quick brown fox jumps over the lazy dog. The dog sleeps;
the fox runs away! Is the fox quick? Yes, the fox is quick.
"""


def clean_words(text):
    """Lowercase the text, remove punctuation, and split into words."""
    remove_punctuation = str.maketrans("", "", string.punctuation)
    return text.lower().translate(remove_punctuation).split()


def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


words = clean_words(TEXT)
counts = count_words(words)

print("Words:       ", len(words))
print("Unique words:", len(counts))
print("Longest word:", max(words, key=len))

# Sort (word, count) pairs by count, highest first.
ranked = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
for word, count in ranked[:5]:
    print(f"{word:<8}{'#' * count} {count}")

# "lambda pair: pair[1]" is a tiny unnamed function. Day 23 covers lambdas.

# YOUR TURN
# 1. Ignore common words such as "the" and "is".
# 2. Count the sentences (they end with . ! or ?).
# 3. Paste in a paragraph from a news article and analyze it.
