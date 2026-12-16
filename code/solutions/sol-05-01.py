# -*- coding: utf-8 -*-
# 5.1 최소비용과 최대보상 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def max_reward(w):
    h, m = len(w), len(w[0])
    dp = [[0] * m for _ in range(h)]
    dp[0][0] = w[0][0]
    for x in range(1, m):
        dp[0][x] = w[0][x] + dp[0][x-1]
    for y in range(1, h):
        dp[y][0] = w[y][0] + dp[y-1][0]
        for x in range(1, m):
            dp[y][x] = w[y][x] + max(
                dp[y-1][x], dp[y][x-1])
    return dp[-1][-1]

w = [[2, 5, -4, 3],
     [1, -2, 8, 1],
     [4, 3, -1, 6]]
print(max_reward(w))  # 20

# --- 본문 2 ---
def min_cost(c, blocked=()):
    h, m = len(c), len(c[0])
    blocked = set(blocked)
    inf = float('inf')
    dp = [[inf] * m for _ in range(h)]
    for y in range(h):
        for x in range(m):
            if (x, y) in blocked:
                continue
            if x == 0 and y == 0:
                dp[y][x] = c[y][x]
                continue
            left = dp[y][x-1] if x > 0 else inf
            below = dp[y-1][x] if y > 0 else inf
            dp[y][x] = c[y][x] + min(left, below)
    return dp[-1][-1]

c = [[3, 4, 2], [2, 8, 1], [5, 1, 3]]
print(min_cost(c))                  # 13
print(min_cost(c, {(2, 1)}))        # 14
print(min_cost(c, {(0, 1), (1, 0)})) # inf

# --- 해설 1 ---
c = [[3, 4, 2], [2, 8, 1], [5, 1, 3]]
print(min_cost(c, {(2, 1)}))         # 14
print(min_cost(c, {(1, 0), (0, 1)})) # inf

# --- 해설 2 ---
w = [[2, 5, -4, 3],
     [1, -2, 8, 1],
     [4, 3, -1, 6]]
c = [[-v for v in row] for row in w]
print(-min_cost(c, {(2, 1)}))  # 15
