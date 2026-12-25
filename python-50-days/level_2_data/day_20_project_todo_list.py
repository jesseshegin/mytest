"""
Day 20 - PROJECT: a to-do list that remembers
You will combine: lists, dictionaries, functions, files and error handling.
"""

from pathlib import Path

FILE = Path(__file__).parent / "todo.txt"


def load():
    """Each line is saved as 'done|text', for example '0|buy milk'."""
    if not FILE.exists():
        return []
    tasks = []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        done, text = line.split("|", 1)
        tasks.append({"text": text, "done": done == "1"})
    return tasks


def save(tasks):
    lines = [f"{int(task['done'])}|{task['text']}\n" for task in tasks]
    FILE.write_text("".join(lines), encoding="utf-8")


def show(tasks):
    if not tasks:
        print("  (nothing to do)")
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"  {number}. [{mark}] {task['text']}")


def pick(tasks, text):
    """Turn the number the user typed into a list position."""
    index = int(text) - 1
    if not 0 <= index < len(tasks):
        raise ValueError
    return index


def main():
    tasks = load()
    print("Commands: add <text> | done <number> | delete <number> | quit")
    while True:
        show(tasks)
        command, _, argument = input("> ").strip().partition(" ")
        try:
            if command == "add" and argument:
                tasks.append({"text": argument, "done": False})
            elif command == "done":
                tasks[pick(tasks, argument)]["done"] = True
            elif command == "delete":
                tasks.pop(pick(tasks, argument))
            elif command == "quit":
                print("Bye!")
                break
            else:
                print("I did not understand that.")
        except ValueError:
            print("Please give a valid task number.")
        save(tasks)


# This is true only when you run this file directly, not when you import it.
if __name__ == "__main__":
    main()

# YOUR TURN
# 1. Add a command "undo <number>" that marks a task as not done.
# 2. Add a command "clear" that deletes all finished tasks.
# 3. Add priorities (high / low) and show high priority tasks first.
