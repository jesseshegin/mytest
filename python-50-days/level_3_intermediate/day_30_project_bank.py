"""
Day 30 - PROJECT: a bank
You will combine: classes, inheritance, custom errors and special methods.
"""

from datetime import datetime
from decimal import Decimal      # exact decimals: 0.1 + 0.2 is wrong with floats


class BankError(Exception):
    """Parent of all our errors, so callers can catch them together."""


class InsufficientFunds(BankError):
    def __init__(self, needed, available):
        super().__init__(f"need {needed}, but only {available} available")


class Account:
    def __init__(self, owner, balance="0"):
        self.owner = owner
        self._balance = Decimal(balance)
        self.history = []

    @property
    def balance(self):
        """Read it as account.balance. It cannot be set from outside."""
        return self._balance

    def available(self):
        return self._balance

    def deposit(self, amount):
        amount = self._check(amount)
        self._balance += amount
        self._log("deposit", amount)

    def withdraw(self, amount):
        amount = self._check(amount)
        if amount > self.available():
            raise InsufficientFunds(amount, self.available())
        self._balance -= amount
        self._log("withdraw", amount)

    @staticmethod
    def _check(amount):
        amount = Decimal(str(amount))
        if amount <= 0:
            raise BankError("amount must be positive")
        return amount

    def _log(self, kind, amount):
        self.history.append((datetime.now(), kind, amount))

    def __str__(self):
        return f"{type(self).__name__}({self.owner}: {self.balance:.2f})"


class SavingsAccount(Account):
    def add_interest(self, percent):
        self.deposit(self.balance * Decimal(str(percent)) / 100)


class CheckingAccount(Account):
    def __init__(self, owner, balance="0", overdraft="100"):
        super().__init__(owner, balance)
        self.overdraft = Decimal(overdraft)

    def available(self):              # changes the rule, reuses withdraw()
        return self._balance + self.overdraft


def transfer(source, target, amount):
    source.withdraw(amount)           # if this fails, nothing is deposited
    target.deposit(amount)


if __name__ == "__main__":
    savings = SavingsAccount("Asha", "1000")
    checking = CheckingAccount("Ben", "50")

    savings.add_interest(2.5)
    transfer(savings, checking, "200.50")
    checking.withdraw(300)            # allowed: uses the overdraft
    print(savings, checking, sep="\n")

    for attempt in (lambda: checking.withdraw(500), lambda: savings.deposit(-1)):
        try:
            attempt()
        except BankError as error:
            print(f"{type(error).__name__}: {error}")

    for when, kind, amount in savings.history:
        print(f"{when:%H:%M:%S} {kind:<9}{amount:>9.2f}")

# YOUR TURN
# 1. Add a Bank class that holds accounts and finds them by owner.
# 2. Limit savings accounts to 3 withdrawals.
# 3. Save all accounts to JSON and load them again (Decimal needs str()).
