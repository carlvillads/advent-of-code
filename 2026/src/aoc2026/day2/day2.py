"""Day 2: Fulminating Farmland"""

from itertools import cycle

with open("/Users/cv/projects/aoc/2026/inputs/input_day2.txt", "r") as file:
    instructions = list(file.read().rstrip())

program = cycle(list("roygbv"))
next(program)

distance_traveled = 0

for instruction in instructions:
    for i, location in enumerate(program, start=1):
        if location == instruction:
            distance_traveled += i
            break

print("part 1:", distance_traveled)
