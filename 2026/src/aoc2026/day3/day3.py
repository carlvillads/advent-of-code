"""Day 3: Foggy Forest"""

#%%
from itertools import combinations

import numpy as np

with open("/Users/cv/projects/aoc/2026/inputs/input_day3.txt", "r") as file:
    forest_map = file.read().splitlines()

for i, line in enumerate(forest_map):
    newline = list(line)
    # newline = [0 if c == "." else 1 for c in newline]
    forest_map[i] = newline

# %%
num_squares = 0

for i, row in enumerate(forest_map):
    trees = []
    for j in range(len(row)):
        if row[j] == "#":
            trees.append(j)

    pairs = list(combinations(trees,2))
    for pair in pairs:
        a, b = pair
        length_side = b - a
        j = i + length_side
        if j < len(forest_map) and forest_map[j][a] == "#" and forest_map[j][b] == "#":
                num_squares += 1

print("part 1:", num_squares)
# %%
