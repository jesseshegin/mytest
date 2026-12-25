"""
Day 7 - While loops
You will learn: repeating while something is true, break, a small game.
"""

import random   # a module that comes with Python; more on modules on day 21

# The loop repeats until the condition becomes false.
countdown = 5
while countdown > 0:
    print(countdown)
    countdown -= 1      # short for countdown = countdown - 1
print("Lift off!")

# Game: guess the number.
secret = random.randint(1, 20)
attempts = 0
print("\nI am thinking of a number from 1 to 20.")

while True:             # loops forever, until break
    guess = int(input("Your guess: "))
    attempts += 1
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Correct! You needed {attempts} attempts.")
        break

# YOUR TURN
# 1. Allow only 5 attempts, then reveal the number.
# 2. Use a while loop to add the numbers from 1 to 100 (answer: 5050).
# 3. What is the best strategy for this game? Day 41 has the answer.
