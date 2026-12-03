"""Day 3: Foggy Forest"""

# %%
from itertools import combinations

import numpy as np

with open("/Users/cv/projects/aoc/2026/inputs/input_day3.txt", "r") as file:
    forest_map = [list(line) for line in file.read().splitlines()]

# %%
num_squares = 0

for i, row in enumerate(forest_map):
    trees = []
    for j in range(len(row)):
        if row[j] == "#":
            trees.append(j)

    pairs = list(combinations(trees, 2))
    for pair in pairs:
        a, b = pair
        length_side = b - a
        j = i + length_side
        if j < len(forest_map) and forest_map[j][a] == "#" and forest_map[j][b] == "#":
            num_squares += 1

print("part 1:", num_squares)

# %%
tree_grid = np.asarray(forest_map) == "#"
tree_coords = np.argwhere(tree_grid)
i, j = np.triu_indices(len(tree_coords), 1)
p1 = tree_coords[i]
p2 = tree_coords[j]

distance = p2 - p1
rot = np.column_stack((-distance[:, 1], distance[:, 0]))

p3 = p1 + rot
p4 = p2 + rot

shape = np.array(tree_grid.shape)
in_map = ((p3 >= 0) & (p3 < shape)).all(axis=1) & ((p4 >= 0) & (p4 < shape)).all(axis=1)
p3 = p3[in_map]
p4 = p4[in_map]

squares = tree_grid[p3[:, 0], p3[:, 1]] & tree_grid[p4[:, 0], p4[:, 1]]

print("part 2:", int(squares.sum() / 2))
