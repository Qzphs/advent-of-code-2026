"""
Advent of Code 2026 - Day 2
"""

import itertools
import sys

program = sys.stdin.read().strip()

# Sorted in optimal transition order
# Robot should use all r instructions, then all v, etc
counts = [
    program.count("r"),
    program.count("v"),
    program.count("b"),
    program.count("g"),
    program.count("y"),
    program.count("o"),
]

# 6 per instruction, excluding the initial instruction for each colour
# as the robot transitions
distance = 6 + sum((6 * (count - 1) for count in counts if count))

# Account for transitions (swapping from one colour to another colour)
transitions = [i for i in range(len(counts)) if counts[i]]
for a, b in itertools.pairwise(transitions):
    distance += 6 - (b - a)

print(distance)
