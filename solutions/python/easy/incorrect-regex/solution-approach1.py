# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/incorrect-regex/problem?isFullScreen=true
# Problem     Incorrect Regex
# Difficulty  Easy
# Subdomain   Errors and Exceptions
# Platform    HackerRank
# Language    python
# Status      Accepted
# Submitted   2027-01-01, 06:58 p.m.
# ──────────────────────────────────────────────────

import re

for _ in range(int(raw_input())):
    try:
        s = raw_input()
        re.compile(s)
        print("True")
    except re.error:
        print("False")
