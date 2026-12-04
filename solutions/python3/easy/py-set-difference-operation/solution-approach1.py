# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/py-set-difference-operation/problem?isFullScreen=true
# Problem     Set .difference() Operation
# Difficulty  Easy
# Subdomain   Sets
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-04, 10:51 p.m.
# ──────────────────────────────────────────────────

n = int(input())
A = set(map(int, input().split()))
m = int(input())
B = set(map(int, input().split()))
print(len(A - B))
