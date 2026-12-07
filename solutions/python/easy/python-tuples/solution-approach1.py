# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-tuples/problem?isFullScreen=true
# Problem     Tuples 
# Difficulty  Easy
# Subdomain   Basic Data Types
# Platform    HackerRank
# Language    python
# Status      Accepted
# Submitted   2026-12-07, 11:59 a.m.
# ──────────────────────────────────────────────────

n = int(raw_input())
t = tuple(map(int, raw_input().split()))
print(hash(t))
