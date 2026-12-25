"""
Day 10 - PROJECT: FizzBuzz and prime numbers
You will combine: loops, conditions and functions.
Both are classic interview questions.
"""


def fizzbuzz(number):
    """Multiples of 3 -> Fizz, of 5 -> Buzz, of both -> FizzBuzz."""
    # Check the "both" case first, or it would never be reached.
    if number % 15 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return str(number)


def is_prime(number):
    """A prime is divisible only by 1 and itself."""
    if number < 2:
        return False
    divisor = 2
    # If number = a * b, one of them is at most the square root,
    # so there is no need to check any further than that.
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


for n in range(1, 21):
    print(fizzbuzz(n), end=" ")
print()

print("Primes below 50:")
for n in range(50):
    if is_prime(n):
        print(n, end=" ")
print()

# YOUR TURN
# 1. Extend FizzBuzz: multiples of 7 print "Bang".
# 2. Write a function that returns the first n primes.
# 3. Without looking, write fizzbuzz again from memory.
