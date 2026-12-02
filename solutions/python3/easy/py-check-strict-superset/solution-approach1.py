# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/py-check-strict-superset/problem?isFullScreen=true
# Problem     Check Strict Superset
# Difficulty  Easy
# Subdomain   Sets
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 08:39 p.m.
# ──────────────────────────────────────────────────

A = set(input().split())
n = int(input())
print(all(A > set(input().split()) for _ in range(n)))
