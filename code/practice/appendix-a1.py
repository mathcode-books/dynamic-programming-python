# -*- coding: utf-8 -*-
# 부록 A.1 Python 핵심 문법
# Execute in order. Generated from the book source.

# --- 문법 예제 1 ---
x = 7
print(x // 2, x % 2)     # 3 1
if x % 2 == 0:
    print("even")
else:
    print("odd")
assert 2**5 == 32

# --- 문법 예제 2 ---
n = 8
dp = [0] * (n + 1)
dp[1] = 1
for i in range(2, n + 1):
    dp[i] = dp[i-1] + dp[i-2]
print(dp[n])              # 21
print(dp[:4])             # [0, 1, 1, 2]

# --- 문법 예제 3 ---
a = [2, 3, 4]
b = [5, 7, 8]
assert len(a) == len(b)
for i, x in enumerate(a):
    print(i, x)
print(sum(x*y for x, y in zip(a, b)))  # 63

# --- 문법 예제 4 ---
bad = [[0]*3]*2
bad[0][1] = 9
assert bad[1][1] == 9

good = [[0]*3 for _ in range(2)]
good[0][1] = 9
assert good[1][1] == 0

# --- 문법 예제 5 ---
def fact(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n == 0:
        return 1
    return n * fact(n-1)

assert fact(5) == 120

# --- 문법 예제 6 ---
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

assert fib(10) == 55
fib.cache_clear()

# --- 문법 예제 7 ---
from collections import defaultdict
dp = {(0, 0): 1}
for t in range(3):
    nxt = defaultdict(int)
    for (s, k), v in dp.items():
        nxt[s+1, k] += v
        nxt[s+2, k+1] += v
    dp = nxt
assert sum(dp.values()) == 8
assert dp[5, 2] == 3

# --- 문법 예제 8 ---
inf = float('inf')
assert min([], default=inf) == inf
assert max([], default=-inf) == -inf
choices = [(2, 5), (3, 7), (4, 8)]
valid = [(c,v) for c,v in choices if c <= 3]
best = max(valid, key=lambda x: x[1])
assert best == (3, 7)

# --- 문법 예제 9 ---
from fractions import Fraction as F
from itertools import product
p = F(2, 3)
prob = sum(p**sum(a)*(1-p)**(3-sum(a))
           for a in product((0,1), repeat=3)
           if sum(a) == 2)
assert prob == F(4, 9)

# --- 문법 예제 10 ---
import random
rng = random.Random(2026)
N = 1000
hits = sum(rng.random() < 2/3 for _ in range(N))
assert 0 <= hits <= N
print(hits/N)
