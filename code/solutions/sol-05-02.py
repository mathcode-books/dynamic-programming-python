# -*- coding: utf-8 -*-
# 5.2 탐욕적 선택의 한계 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def greedy_coins(amount, coins):
    used = []
    for d in sorted(set(coins), reverse=True):
        q, amount = divmod(amount, d)
        used.extend([d] * q)
    if amount != 0:
        return None
    return used

print(greedy_coins(6, [1, 3, 4]))
print(greedy_coins(10, [1, 3, 4]))
print(greedy_coins(6, [3, 4]))

# --- 본문 2 ---
def optimal_counts(limit, coins):
    inf = float('inf')
    dp = [inf] * (limit + 1)
    dp[0] = 0
    for s in range(1, limit + 1):
        for d in coins:
            if d <= s:
                dp[s] = min(dp[s], 1 + dp[s-d])
    return dp

coins = [1, 3, 4]
dp = optimal_counts(12, coins)
for s in range(13):
    used = greedy_coins(s, coins)
    if used is not None and len(used) > dp[s]:
        print(s, len(used), dp[s])

# --- 해설 1 ---
coins = [1, 3, 4]
dp = optimal_counts(18, coins)
for s in range(13, 19):
    g = len(greedy_coins(s, coins))
    if g > dp[s]:
        print(s, g, dp[s])

# --- 해설 2 ---
coins = [3, 4]
dp = optimal_counts(9, coins)
for s in [5, 6, 7, 9]:
    print(s, greedy_coins(s, coins), dp[s])
