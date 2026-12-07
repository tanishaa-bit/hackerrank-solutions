# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/python-lists/problem?isFullScreen=true
# Problem     Lists
# Difficulty  Easy
# Subdomain   Basic Data Types
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 11:54 a.m.
# ──────────────────────────────────────────────────

if __name__ == '__main__':
    N = int(input())
    arr = []

    for _ in range(N):
        cmd = input().split()

        if cmd[0] == 'insert':
            arr.insert(int(cmd[1]), int(cmd[2]))
        elif cmd[0] == 'print':
            print(arr)
        elif cmd[0] == 'remove':
            arr.remove(int(cmd[1]))
        elif cmd[0] == 'append':
            arr.append(int(cmd[1]))
        elif cmd[0] == 'sort':
            arr.sort()
        elif cmd[0] == 'pop':
            arr.pop()
        elif cmd[0] == 'reverse':
            arr.reverse()
