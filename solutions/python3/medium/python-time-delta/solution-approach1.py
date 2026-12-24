# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-time-delta/problem?isFullScreen=true
# Problem     Time Delta
# Difficulty  Medium
# Subdomain   Date and Time
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-24, 12:23 p.m.
# ──────────────────────────────────────────────────


import datetime

for _ in range(int(input())):
    t1 = input()
    t2 = input()

    time1 = datetime.datetime.strptime(t1, "%a %d %b %Y %H:%M:%S %z")
    time2 = datetime.datetime.strptime(t2, "%a %d %b %Y %H:%M:%S %z")

    difference = abs(int((time1 - time2).total_seconds()))

    print(difference)
