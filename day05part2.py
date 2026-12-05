"""
Advent of Code 2026 - Day 5 (Part Two)
"""


class Operation:

    def apply(self, number: int) -> int:
        """Return the new number after applying this operation to it."""


class Append(Operation):  # [A]

    def __init__(self, a: int):
        self.a = a

    def apply(self, number):
        return number * 10 + self.a


class Multiply(Operation):  # [*A]

    def __init__(self, a: int):
        self.a = a

    def apply(self, number):
        return number * self.a


class Divide(Operation):  # [/A]

    def __init__(self, a: int):
        self.a = a

    def apply(self, number):
        return number // self.a


class Replace(Operation):  # [A->B]

    def __init__(self, a: int, b: int):
        self.a = a
        self.b = b

    def apply(self, number):
        return int(str(number).replace(str(self.a), str(self.b)))


class Octal(Operation):  # [oct]

    def apply(self, number):
        return int(oct(number)[2:])


class Backspace(Operation):  # [bksp]

    def apply(self, number):
        return number // 10


# Mock input
operations: list[Operation] = [
    Append(9),
    Multiply(9),
    Divide(2),
    Replace(1, 9),
    Octal(),
    Backspace(),
]

# Puzzle input
operations: list[Operation] = [
    Multiply(6),
    Replace(1, 9),
    Append(9),
    Append(3),
    Replace(0, 4),
    Octal(),
    Backspace(),
    Divide(3),
    Multiply(5),
]


numbers: set[int] = {0}
search: list[int] = [0]

while search:
    number = search.pop()
    for operation in operations:
        result = operation.apply(number)
        if result > 9999:
            continue
        if result in numbers:
            continue
        numbers.add(result)
        search.append(result)


print(sum(numbers))
