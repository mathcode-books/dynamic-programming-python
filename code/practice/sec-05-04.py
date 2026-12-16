# -*- coding: utf-8 -*-
# 5.4 배낭 문제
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
