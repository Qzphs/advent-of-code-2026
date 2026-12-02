"""
Advent of Code 2026 - Day 2
"""

import enum
import sys


class Waypoint(enum.Enum):

    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5

    @classmethod
    def from_input(cls, symbol: str):
        return Waypoint("roygbv".index(symbol))

    def distance(self, other: "Waypoint"):
        if self.value < other.value:
            return other.value - self.value
        else:
            return 6 + (other.value - self.value)


class Robot:

    def __init__(self):
        self.position = Waypoint.RED
        self.total_distance = 0

    def step(self, waypoint: Waypoint):
        distance = self.position.distance(waypoint)
        self.total_distance += distance
        self.position = waypoint


robot = Robot()

for waypoint in sys.stdin.read().strip():
    robot.step(Waypoint.from_input(waypoint))

print(robot.total_distance)
