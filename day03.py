"""
Advent of Code 2026 - Day 3
"""

import dataclasses
import itertools
import sys


@dataclasses.dataclass(frozen=True)
class Tree:

    u: int
    v: int


class Forest:

    def __init__(self):
        self.trees: set[Tree] = set()

    def square_pairs(self):
        # only main diagonals are included
        # (cross diagonals excluded due to missing abs())
        return (
            (a, b)
            for a, b in itertools.combinations(self.trees, r=2)
            if a.u != b.u
            and a.v != b.v
            and (b.u - a.u) == (b.v - a.v)
            and Tree(a.u, b.v) in self.trees
            and Tree(b.u, a.v) in self.trees
        )


forest = Forest()

for u, row in enumerate(sys.stdin.read().splitlines()):
    for v, symbol in enumerate(row):
        if symbol == ".":
            continue
        forest.trees.add(Tree(u, v))

print(len(list(forest.square_pairs())))
