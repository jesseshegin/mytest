"""
Day 40 - PROJECT: a command-line expense tracker
You will combine: argparse, SQLite, dataclasses, type hints, context managers.

Try:
    python day_40_project_expense_tracker.py add 12.50 food "Lunch with Ben"
    python day_40_project_expense_tracker.py list --category food
    python day_40_project_expense_tracker.py report
    python day_40_project_expense_tracker.py --help
"""

import argparse
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATABASE = Path(__file__).parent / "expenses.db"


@dataclass
class Expense:
    id: int
    day: str
    cents: int              # whole cents avoid rounding errors
    category: str
    note: str


@contextmanager
def open_database(path: Path | str = DATABASE) -> Iterator[sqlite3.Connection]:
    db = sqlite3.connect(path)
    try:
        db.execute("""CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY, day TEXT, cents INTEGER,
            category TEXT, note TEXT)""")
        with db:
            yield db
    finally:
        db.close()


def add(db: sqlite3.Connection, cents: int, category: str, note: str) -> int:
    cursor = db.execute(
        "INSERT INTO expenses (day, cents, category, note) VALUES (?, ?, ?, ?)",
        (date.today().isoformat(), cents, category.lower(), note))
    return cursor.lastrowid or 0


def find(db: sqlite3.Connection, category: str | None = None) -> list[Expense]:
    sql, values = "SELECT id, day, cents, category, note FROM expenses", []
    if category:
        sql += " WHERE category = ?"
        values.append(category.lower())
    return [Expense(*row) for row in db.execute(sql + " ORDER BY id", values)]


def totals(db: sqlite3.Connection) -> list[tuple[str, int]]:
    return db.execute("""SELECT category, SUM(cents) FROM expenses
                         GROUP BY category ORDER BY SUM(cents) DESC""").fetchall()


def parse_amount(text: str) -> int:
    """argparse calls this and shows a tidy message if it fails."""
    try:
        cents = Decimal(text) * 100
        if cents <= 0 or cents != int(cents):
            raise ValueError
    except (InvalidOperation, ValueError, OverflowError):
        raise argparse.ArgumentTypeError(f"{text!r} is not a valid amount") from None
    return int(cents)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Track your expenses.")
    commands = parser.add_subparsers(dest="command")

    add_command = commands.add_parser("add", help="add an expense")
    add_command.add_argument("amount", type=parse_amount)
    add_command.add_argument("category")
    add_command.add_argument("note", nargs="?", default="")

    list_command = commands.add_parser("list", help="show expenses")
    list_command.add_argument("--category")

    commands.add_parser("report", help="totals per category")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        return

    with open_database() as db:
        if args.command == "add":
            print("Saved as number", add(db, args.amount, args.category, args.note))
        elif args.command == "list":
            for e in find(db, args.category):
                print(f"{e.id:>3} {e.day} {e.cents / 100:>9.2f} {e.category:<10} {e.note}")
        elif args.command == "report":
            for category, cents in totals(db):
                print(f"{category:<10} {cents / 100:>9.2f}")


if __name__ == "__main__":
    main()

# YOUR TURN
# 1. Add a "delete <id>" command.
# 2. Add --month 2026-01 to the report command.
# 3. Write unit tests using open_database(":memory:").
