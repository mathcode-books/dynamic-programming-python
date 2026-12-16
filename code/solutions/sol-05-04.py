# -*- coding: utf-8 -*-
# 5.4 배낭 문제 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def knapsack(items, W):
    n = len(items)
    dp = [[0] * (W+1) for _ in range(n+1)]
    for i in range(1, n+1):
        wi, vi = items[i-1]
        for w in range(W+1):
            dp[i][w] = dp[i-1][w]
            if w >= wi:
                dp[i][w] = max(dp[i][w],
                               vi + dp[i-1][w-wi])
    return dp

items = [(1, 2), (3, 5), (4, 7), (5, 9)]
dp = knapsack(items, 7)
print(dp[-1][-1], dp[-1])

# --- 해설 1 ---
def unbounded(items, W):
    dp = [[0]*(W+1) for _ in range(len(items)+1)]
    for i, (wi, vi) in enumerate(items, 1):
        for w in range(W+1):
            dp[i][w] = dp[i-1][w]
            if w >= wi:
                dp[i][w] = max(dp[i][w], vi + dp[i][w-wi])
    return dp[-1][-1]
print(unbounded([(2, 3), (3, 4)], 4))

# --- 해설 2 ---
from functools import lru_cache
items = [(2,3,5), (3,2,6), (4,4,9), (1,2,3)]
@lru_cache(maxsize=None)
def two_limits(i, w, b):
    if i == 0:
        return 0
    wi, bi, vi = items[i-1]
    ans = two_limits(i-1, w, b)
    if w >= wi and b >= bi:
        ans = max(ans, vi + two_limits(
                  i-1, w-wi, b-bi))
    return ans
print(two_limits(4, 6, 5))
