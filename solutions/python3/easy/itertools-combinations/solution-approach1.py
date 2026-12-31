# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/itertools-combinations/problem?isFullScreen=true
# Problem     itertools.combinations()
# Difficulty  Easy
# Subdomain   Itertools
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-31, 09:31 p.m.
# ──────────────────────────────────────────────────

from itertools import combinations

s, k = input().split()
s = sorted(s)

for i in range(1, int(k) + 1):
    for c in combinations(s, i):
        print(''.join(c))
