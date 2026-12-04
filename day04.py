"""
Advent of Code 2026 - Day 4
"""

import sys


def printable(barcode: str, c: int):
    """Check if barcode can be printed with c instructions."""
    for i in range(c):
        part = barcode[i::c]
        alphabet = set(part).difference("?")
        if len(alphabet) > 1:
            return False
    return True


def cost(barcode: str):
    """Return the minimum required instructions for given barcode."""
    for c in range(1, len(barcode)):
        if printable(barcode, c):
            return c
    return len(barcode)


print(sum(cost(barcode) for barcode in sys.stdin.read().splitlines()))
