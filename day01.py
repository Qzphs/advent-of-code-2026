"""
Advent of Code 2026 - Day 1
"""

import sys

numbers = [int(number) for number in sys.stdin.read().splitlines()]
frequencies = {number: numbers.count(number) for number in numbers}
ranking = sorted(set(numbers), key=lambda n: frequencies[n], reverse=True)
print(ranking[0] * ranking[1] * ranking[2])
