# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/write-a-function/problem?isFullScreen=true
# Problem     Write a function
# Difficulty  Medium
# Subdomain   Introduction
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-01, 07:26 p.m.
# ──────────────────────────────────────────────────

def is_leap(year):
    leap = False
    leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
    return leap
    
