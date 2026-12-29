# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/py-set-discard-remove-pop/problem?isFullScreen=true
# Problem     Set .discard(), .remove() & .pop()
# Difficulty  Easy
# Subdomain   Sets
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 08:08 p.m.
# ──────────────────────────────────────────────────

n = int(input())
s = set(map(int, input().split()))
num_cmds = int(input())

for _ in range(num_cmds):
    cmd = input().split()
    if cmd[0] == "pop":
        if s:
            s.pop()
    elif cmd[0] == "remove":
        val = int(cmd[1])
        if val in s:
            s.remove(val)
    elif cmd[0] == "discard":
        s.discard(int(cmd[1]))

print(sum(s))
