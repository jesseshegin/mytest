"""
Day 49 - Build your own programming language
You will learn: tokenizer -> parser -> evaluator, how languages work inside.

Grammar (each rule calls the one below it, which gives * priority over +):
    statement  = NAME "=" expression | expression
    expression = term   (("+" | "-") term)*
    term       = unary  (("*" | "/") unary)*
    unary      = "-" unary | power
    power      = atom   ("^" unary)?
    atom       = NUMBER | NAME | NAME "(" expression ")" | "(" expression ")"
"""

import math
import operator
import re

TOKEN = re.compile(r"\s*(?:(\d+\.?\d*|\.\d+)|([A-Za-z_]\w*)|([-+*/^()=]))")
FUNCTIONS = {"sqrt": math.sqrt, "abs": abs, "sin": math.sin}
OPERATORS = {"+": operator.add, "-": operator.sub, "*": operator.mul,
             "/": operator.truediv, "^": operator.pow}


def tokenize(text):
    """'2 * x' -> [('number', 2.0), ('op', '*'), ('name', 'x'), ('end', None)]"""
    text, position, tokens = text.rstrip(), 0, []
    while position < len(text):
        match = TOKEN.match(text, position)
        if not match:
            raise SyntaxError(f"unexpected text: {text[position:]!r}")
        number, name, op = match.groups()
        if number:
            tokens.append(("number", float(number)))
        elif name:
            tokens.append(("name", name))
        else:
            tokens.append(("op", op))
        position = match.end()
    return tokens + [("end", None)]


class Parser:
    """Turns tokens into a tree of tuples, e.g. ('+', ('number', 1), ...)."""

    def __init__(self, tokens):
        self.tokens, self.position = tokens, 0

    def peek(self, offset=0):
        return self.tokens[min(self.position + offset, len(self.tokens) - 1)]

    def take(self):
        token = self.peek()
        self.position += 1
        return token

    def accept(self, *ops):
        kind, value = self.peek()
        return self.take()[1] if kind == "op" and value in ops else None

    def expect(self, op):
        if not self.accept(op):
            raise SyntaxError(f"expected {op!r}, got {self.peek()[1]!r}")

    def parse(self):
        if self.peek()[0] == "name" and self.peek(1) == ("op", "="):
            name = self.take()[1]
            self.take()
            tree = ("assign", name, self.expression())
        else:
            tree = self.expression()
        if self.peek()[0] != "end":
            raise SyntaxError(f"unexpected {self.peek()[1]!r}")
        return tree

    def expression(self):
        left = self.term()
        while op := self.accept("+", "-"):
            left = (op, left, self.term())
        return left

    def term(self):
        left = self.unary()
        while op := self.accept("*", "/"):
            left = (op, left, self.unary())
        return left

    def unary(self):
        return ("negate", self.unary()) if self.accept("-") else self.power()

    def power(self):
        base = self.atom()
        return ("^", base, self.unary()) if self.accept("^") else base

    def atom(self):
        if self.accept("("):
            tree = self.expression()
            self.expect(")")
            return tree
        kind, value = self.take()
        if kind == "name" and self.accept("("):
            argument = self.expression()
            self.expect(")")
            return ("call", value, argument)
        if kind in ("number", "name"):
            return (kind, value)
        raise SyntaxError(f"unexpected {value!r}" if value else "unexpected end")


def evaluate(tree, variables):
    match tree:
        case ("number", value):
            return value
        case ("name", name):
            if name not in variables:
                raise NameError(f"{name} is not defined")
            return variables[name]
        case ("assign", name, value):
            variables[name] = evaluate(value, variables)
            return variables[name]
        case ("negate", value):
            return -evaluate(value, variables)
        case ("call", name, argument):
            if name not in FUNCTIONS:
                raise NameError(f"no function called {name}")
            return FUNCTIONS[name](evaluate(argument, variables))
        case (op, left, right):
            return OPERATORS[op](evaluate(left, variables),
                                 evaluate(right, variables))


def run(line, variables):
    return evaluate(Parser(tokenize(line)).parse(), variables)


if __name__ == "__main__":
    print(Parser(tokenize("1 + 2 * x")).parse())
    memory = {"pi": math.pi}
    for line in ["1 + 2 * 3", "(1 + 2) * 3", "2 ^ 3 ^ 2", "-2 ^ 2", "r = 5",
                 "pi * r ^ 2", "sqrt(16) + abs(-3)", "1 / 0", "2 +", "y * 2", "3 $ 4"]:
        try:
            print(f"{line:<20} = {run(line, memory):g}")
        except (SyntaxError, NameError, ArithmeticError, ValueError) as error:
            print(f"{line:<20} ! {type(error).__name__}: {error}")

# YOUR TURN
# 1. Add the % operator.
# 2. Add an interactive prompt that reads lines until "quit".
# 3. Add comparisons (<, >) and "if a then b else c".
