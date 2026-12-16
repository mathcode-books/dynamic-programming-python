# -*- coding: utf-8 -*-
# 6.2 확률의 점화식 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from fractions import Fraction as F

def dice_sum(n, weights):
    if n < 0 or not weights or min(weights) < 0:
        raise ValueError("invalid input")
    if sum(weights) != 1:
        raise ValueError("weights must sum to 1")
    dp = [F(1)]
    for _ in range(n):
        nxt = [F(0)] * (len(dp)+len(weights))
        for s, v in enumerate(dp):
            for d, q in enumerate(weights, 1):
                nxt[s+d] += v*q
        dp = nxt
        assert sum(dp) == 1
    return dp

p = dice_sum(5, [F(1,6)]*6)
print(p[18])
assert p[18] == F(65,648)
print(sum(p[:19]))

# --- 본문 2 ---
p = dice_sum(2, [F(1,2), F(1,3), F(1,6)])
print(p[4])
print(sum(p))

# --- 해설 1 ---
assert dice_sum(2, [F(1,6)]*6)[7] == F(1,6)
p = dice_sum(3, [F(1,6)]*6)
assert p[4] + p[5] == F(1,24)
assert dice_sum(4, [F(1,4), F(3,4)])[7] == F(27,64)
