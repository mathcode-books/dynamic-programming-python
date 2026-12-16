# -*- coding: utf-8 -*-
# 6.1 경우의 수와 확률의 관계 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from fractions import Fraction as F
from math import comb

def heads(n, p):
    dp = [F(1)]
    for t in range(n):
        nxt = [F(0)] * (t + 2)
        for k, v in enumerate(dp):
            nxt[k] += (1-p)*v
            nxt[k+1] += p*v
        dp = nxt
        assert sum(dp) == 1
    return dp

for p in [F(1,2), F(2,3)]:
    v = heads(10,p)[4]
    assert v == comb(10,4)*p**4*(1-p)**6
    print(v)

# --- 본문 2 ---
def different_heads(probs):
    dp = [F(1)]
    for p in probs:
        nxt = [F(0)] * (len(dp) + 1)
        for k, v in enumerate(dp):
            nxt[k] += (1-p)*v
            nxt[k+1] += p*v
        dp = nxt
    return dp

print(*different_heads([F(1,2), F(3,4)]))

# --- 해설 1 ---
assert different_heads([F(1,4), F(3,4)]) == [
    F(3,16), F(5,8), F(3,16)]
