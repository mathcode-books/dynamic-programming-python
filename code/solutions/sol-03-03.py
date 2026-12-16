# -*- coding: utf-8 -*-
# 3.3 메모이제이션과 Top-down 방식 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def fib_memo(n, memo):
    if memo[n] is not None:
        return memo[n]

    if n <= 1:
        memo[n] = n
    else:
        memo[n] = (fib_memo(n - 1, memo)
                   + fib_memo(n - 2, memo))
    return memo[n]

memo = [None] * 6
print(fib_memo(5, memo))
print(memo)

# --- 본문 2 ---
def fib_stats(n):
    memo = [None] * (n + 1)
    stats = [0, 0, 0]  # calls, hits, misses

    def solve(k):
        stats[0] += 1
        if memo[k] is not None:
            stats[1] += 1
            return memo[k]
        stats[2] += 1
        if k <= 1:
            memo[k] = k
        else:
            memo[k] = solve(k - 1) + solve(k - 2)
        return memo[k]

    value = solve(n)
    return value, stats

for n in [5, 20]:
    print(n, fib_stats(n))

# --- 본문 3 ---
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(20))
print(fib.cache_info())
print(fib(20))
print(fib.cache_info())

# --- 해설 1 ---
print(fib_stats(6))
# (8, [11, 4, 7])

# --- 해설 2 ---
fib.cache_clear()
for n in [5, 6, 5]:
    print(fib(n), fib.cache_info())
fib.cache_clear()
print(fib.cache_info())

# --- 해설 3 ---
from functools import lru_cache

@lru_cache(maxsize=None)
def count(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return count(n - 2) + count(n - 4)

print(count(10))
print(count.cache_info())
