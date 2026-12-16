# -*- coding: utf-8 -*-
# 3.5 계산량과 알고리즘의 효율성 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from functools import lru_cache

def fib_rec(n):
    if n <= 1:
        return n
    return fib_rec(n-1) + fib_rec(n-2)

@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1:
        return n
    return fib_memo(n-1) + fib_memo(n-2)

# --- 본문 2 ---
def fib_tab(n):
    dp = [0] * (n + 1)
    if n >= 1:
        dp[1] = 1
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

def fib_rolling(n):
    if n == 0:
        return 0
    a, b = 0, 1
    for i in range(2, n+1):
        a, b = b, a+b
    return b

# --- 본문 3 ---
from time import perf_counter
from statistics import median

n = 25
expected = fib_tab(n)
for fn in [fib_rec, fib_memo, fib_tab,
           fib_rolling]:
    samples = []
    for _ in range(5):
        if fn is fib_memo:
            fib_memo.cache_clear()
        start = perf_counter()
        value = fn(n)
        elapsed = perf_counter() - start
        assert value == expected
        samples.append(elapsed)
    print(fn.__name__, value,
          f"{median(samples)*1000:.6f} ms")

# --- 해설 1 ---
def count_coins(N, coins):
    dp = [0] * (N + 1)
    dp[0] = 1
    for j in range(1, N + 1):
        for c in coins:
            if j >= c:
                dp[j] += dp[j - c]
    return dp[N]

print(count_coins(10, [2, 3]))  # 7
