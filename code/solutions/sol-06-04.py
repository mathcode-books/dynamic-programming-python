# -*- coding: utf-8 -*-
# 6.4 최초 도달과 흡수 상태 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from fractions import Fraction as F

def hitting(n, b, p):
    if n < 0 or b < 1 or not 0 <= p <= 1:
        raise ValueError("invalid input")
    dp = {0:F(1)}
    cdf = [F(0)]
    for _ in range(n):
        nxt = {x:F(0) for x in range(-b,b+1)}
        for x,v in dp.items():
            if abs(x)==b:
                nxt[x] += v
            else:
                nxt[x+1] += p*v
                nxt[x-1] += (1-p)*v
        dp = nxt
        cdf.append(dp[-b]+dp[b])
        assert sum(dp.values())==1
    return cdf

f = hitting(4,2,F(1,2))
print(f[-1], f[-1]-f[-2])
assert f[-1]==F(3,4)

# --- 본문 2 ---
f = hitting(6, 3, F(1,2))
print(*f)
print(f[3]-f[2], f[5]-f[4])

# --- 해설 1 ---
f = hitting(6, 2, F(1,2))
assert f[2]-f[1] == F(1,2)
assert f[6] == F(7,8)
assert hitting(2, 2, F(3,4))[-1] == F(5,8)
