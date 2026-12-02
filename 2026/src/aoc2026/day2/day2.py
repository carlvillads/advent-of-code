"""Day 2: Fulminating Farmland"""

from itertools import cycle

with open("/Users/cv/projects/aoc/2026/inputs/input_day2.txt", "r") as file:
    instructions = list(file.read().rstrip())

program = cycle(list("roygbv"))
next(program)

distance_traveled = 0

for instruction in instructions:
    for j, loc in enumerate(program, start=1):
        if loc == instruction:
            distance_traveled += j
            break

print("part 1:", distance_traveled)
