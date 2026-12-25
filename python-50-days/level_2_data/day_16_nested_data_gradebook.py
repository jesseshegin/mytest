"""
Day 16 - Nested data: a gradebook
You will learn: lists inside dictionaries, dictionaries inside lists.
Most real-world data looks like this.
"""

students = [
    {"name": "Asha", "city": "Pune", "marks": {"math": 92, "science": 88}},
    {"name": "Ben", "city": "Leeds", "marks": {"math": 64, "science": 71}},
    {"name": "Chen", "city": "Pune", "marks": {"math": 79, "science": 95}},
]

# Go one step at a time: list -> student -> marks -> subject.
print(students[0]["marks"]["math"])


def average(student):
    marks = student["marks"].values()
    return sum(marks) / len(marks)


print(f"{'Name':<8}{'Math':>6}{'Sci':>6}{'Avg':>8}")   # < left, > right
for student in students:
    marks = student["marks"]
    print(f"{student['name']:<8}{marks['math']:>6}"
          f"{marks['science']:>6}{average(student):>8.1f}")

best = max(students, key=average)    # key says what to compare by
print("Top student:", best["name"])

# Group the students by city.
by_city = {}
for student in students:
    by_city.setdefault(student["city"], []).append(student["name"])
print(by_city)

# YOUR TURN
# 1. Add a fourth student and a third subject, "english", for everyone.
# 2. Print the average mark for each subject.
# 3. List the students whose average is above 80.
