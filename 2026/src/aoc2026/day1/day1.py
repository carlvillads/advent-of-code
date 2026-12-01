"""Day 1: Dusty shed"""
# %%
import numpy as np
import polars as pl

from aoc2026.utils import read_input

# %%
ids = read_input(1)
ids = list(map(int, ids))

s = pl.Series("ids", ids, dtype=pl.Int16)
top3 = s.value_counts(sort=True).top_k(3, by="count").get_column("ids")

# %%
part1_result = top3.product()
print(f"Part 1: {top3[0]}x{top3[1]}x{top3[2]} = {part1_result}") if __name__ == "__main__" else None
# %%
bottom3 = s.value_counts(sort=True).bottom_k(3, by="count").get_column("ids")
part2_result = bottom3.product()
print(f"Part 2: {bottom3[0]}x{bottom3[1]}x{bottom3[2]} = {part2_result}") if __name__ == "__main__" else None
