"""
Day 33 - Context managers
You will learn: how "with" works, and writing your own.
"""

import os
import tempfile
import time
from contextlib import contextmanager, suppress
from pathlib import Path


class Timer:
    """__enter__ runs at the start of the block, __exit__ at the end."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self                         # this is what "as t" receives

    def __exit__(self, error_type, error, traceback):
        self.seconds = time.perf_counter() - self.start
        return False                        # False: do not hide errors


with Timer() as t:
    sum(range(500_000))
print(f"Took {t.seconds:.4f} s")


@contextmanager
def working_directory(path):
    """The short way: code before yield is setup, code after is cleanup."""
    previous = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:                                # runs even if the block fails
        os.chdir(previous)


@contextmanager
def transaction(data):
    """Undo every change to a dictionary if something goes wrong."""
    backup = data.copy()
    try:
        yield data
    except Exception:
        data.clear()
        data.update(backup)
        raise


with tempfile.TemporaryDirectory() as folder:
    with working_directory(folder):
        Path("note.txt").write_text("hi", encoding="utf-8")
        print("Inside:", os.listdir())

account = {"balance": 100}
with suppress(ValueError):                  # ignore this one kind of error
    with transaction(account):
        account["balance"] -= 500
        raise ValueError("not enough money")
print("Rolled back to", account)

# YOUR TURN
# 1. Write a context manager that prints <b> before and </b> after a block.
# 2. Make Timer print its result by itself when the block ends.
# 3. Write one that captures everything printed inside the block
#    (hint: contextlib.redirect_stdout and io.StringIO).
