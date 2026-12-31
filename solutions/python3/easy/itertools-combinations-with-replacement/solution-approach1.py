# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/itertools-combinations-with-replacement/problem?isFullScreen=true
# Problem     itertools.combinations_with_replacement()
# Difficulty  Easy
# Subdomain   Itertools
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-31, 09:32 p.m.
# ──────────────────────────────────────────────────

from itertools import combinations_with_replacement

s, k = input().split()
s = sorted(s)

for c in combinations_with_replacement(s, int(k)):
    print(''.join(c))
