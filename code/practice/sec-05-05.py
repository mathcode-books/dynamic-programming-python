# -*- coding: utf-8 -*-
# 5.5 최적해의 복원
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def coin_choices(amount, coins):
    coins = sorted(set(coins))
    inf = float('inf')
    dp = [inf] * (amount + 1)
    choice = [None] * (amount + 1)
    dp[0] = 0
    for s in range(1, amount + 1):
        for d in coins:
            if d <= s and 1 + dp[s-d] < dp[s]:
                dp[s] = 1 + dp[s-d]
                choice[s] = d
    return dp, choice

# --- 본문 2 ---
def restore_coins(amount, coins):
    dp, choice = coin_choices(amount, coins)
    if dp[amount] == float('inf'):
        return dp[amount], None
    used = []
    s = amount
    while s > 0:
        d = choice[s]
        used.append(d)
        s -= d
    return dp[amount], used

print(restore_coins(16, [4, 6, 9]))
print(restore_coins(7, [4, 6, 9]))
print(restore_coins(0, [4, 6, 9]))

# --- 본문 3 ---
def knapsack_restore(items, W):
    n = len(items)
    dp = [[0]*(W+1) for _ in range(n+1)]
    for i, (wi, vi) in enumerate(items, 1):
        for w in range(W+1):
            dp[i][w] = dp[i-1][w]
            if w >= wi:
                dp[i][w] = max(dp[i][w],
                               vi + dp[i-1][w-wi])
    chosen = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] > dp[i-1][w]:
            chosen.append(i-1)
            w -= items[i-1][0]
    chosen.reverse()
    return dp[n][W], chosen

items = [(1, 2), (3, 5), (4, 7), (5, 9)]
print(knapsack_restore(items, 7))
print(knapsack_restore(items, 5))
