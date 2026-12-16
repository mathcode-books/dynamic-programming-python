# -*- coding: utf-8 -*-
# 5.3 동전 교환 문제 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def min_coin_table(amount, coins):
    coins = sorted(set(coins))
    inf = float('inf')
    dp = [inf] * (amount + 1)
    dp[0] = 0

    for s in range(1, amount + 1):
        for d in coins:
            if d > s:
                break
            dp[s] = min(dp[s], 1 + dp[s-d])

    return dp

v = min_coin_table(16, [4, 6, 9])
print(v[16])
print(v[7])
print(v[0])

# --- 본문 2 ---
def bounded_coins(amount, coins, caps):
    inf = float('inf')
    k = len(coins)
    dp = [[inf] * (amount + 1) for _ in range(k+1)]
    dp[0][0] = 0

    for i in range(1, k+1):
        d, u = coins[i-1], caps[i-1]
        for s in range(amount+1):
            for q in range(min(u, s//d)+1):
                dp[i][s] = min(dp[i][s],
                               q + dp[i-1][s-q*d])
    return dp[k][amount]

print(bounded_coins(18, [4, 6, 9], [3, 2, 1]))

# --- 해설 1 ---
v = min_coin_table(17, [4, 6, 9])
print([v[s] for s in [11, 12, 14, 17]])

# --- 해설 2 ---
from math import gcd

coins = [6, 10, 14]
g = gcd(gcd(coins[0], coins[1]), coins[2])
small = [d//g for d in coins]
v = min_coin_table(28//g, small)
for s in [8, 20, 21, 28]:
    print(s, float('inf') if s%g else v[s//g])

# --- 해설 3 ---
coins = [2, 5, 7]
caps = [3, 1, 1]
v = min_coin_table(15, coins)
for s in [14, 15]:
    print(s, v[s], bounded_coins(s, coins, caps))
