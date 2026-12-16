# -*- coding: utf-8 -*-
# 6.3 여러 상태변수를 이용한 확률 계산 — 해설(본문 포함)
# 위에서부터 순서대로 실행하세요.

# --- 본문 1 ---
from fractions import Fraction as F

def avoid_run(n, p, r):
    if n < 0 or r < 1 or not 0 <= p <= 1:
        raise ValueError("invalid input")
    dp = [F(1)] + [F(0)]*(r-1)
    for _ in range(n):
        dp = [(1-p)*sum(dp)] + [p*v for v in dp[:-1]]
    return sum(dp)

print(avoid_run(5, F(2,3), 3))
print(avoid_run(10, F(1,2), 3))
assert avoid_run(5,F(2,3),3)==F(41,81)

# --- 본문 2 ---
def run_and_count(n, p, r, target):
    dp = {(0, 0): F(1)}
    for _ in range(n):
        nxt = {}
        for (k, j), v in dp.items():
            key = (k, 0)
            nxt[key] = nxt.get(key, F(0)) + (1-p)*v
            if k < target and j+1 < r:
                key = (k+1, j+1)
                nxt[key] = nxt.get(key, F(0)) + p*v
        dp = nxt
    return sum((v for (k, j), v in dp.items()
                if k == target), F(0))

print(run_and_count(5, F(1,2), 2, 2))

# --- 해설 1 ---
assert avoid_run(4, F(1,2), 2) == F(1,2)
assert 1-avoid_run(5, F(1,2), 3) == F(1,4)
assert run_and_count(5, F(1,2), 2, 2) == F(3,16)
