"""Day 1: Dusty shed"""

from collections import Counter

with open("/Users/cv/projects/aoc/2026/inputs/input_day1.txt", "rb") as f:
    ids = Counter(f.read().split())

ranked = sorted(ids, key=ids.__getitem__)
t1, t2, t3 = map(int, ranked[-1:-4:-1])
b1, b2, b3 = map(int, ranked[:3])

print(t1 * t2 * t3)
print(b1 * b2 * b3)
