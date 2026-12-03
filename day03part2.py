"""
Advent of Code 2026 - Day 3 (Part Two)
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
        for a, b in itertools.permutations(self.trees, r=2):
            # (du, dv) is the perpendicular vector to (a -> b)
            # itertools.permutations will account for (b -> a)
            du = b.v - a.v
            dv = a.u - b.u
            if Tree(a.u + du, a.v + dv) not in self.trees:
                continue
            if Tree(b.u + du, b.v + dv) not in self.trees:
                continue
            yield (a, b)


forest = Forest()

for u, row in enumerate(sys.stdin.read().splitlines()):
    for v, symbol in enumerate(row):
        if symbol == ".":
            continue
        forest.trees.add(Tree(u, v))

# Divide by 4 this time as the new algorithm is
# vulnerable to rotational symmetry
print(len(list(forest.square_pairs())) // 4)
