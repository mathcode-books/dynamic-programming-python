# -*- coding: utf-8 -*-
# 4.2 제약조건이 있는 경로
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def blocked_paths(m, n, blocked):
    blocked = set(blocked)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for y in range(n + 1):
        for x in range(m + 1):
            if (x, y) in blocked:
                continue
            if x == 0 and y == 0:
                dp[y][x] = 1
                continue
            if x > 0:
                dp[y][x] += dp[y][x - 1]
            if y > 0:
                dp[y][x] += dp[y - 1][x]
    return dp[n][m]

print(blocked_paths(5, 4, {(2, 2), (3, 1)}))
print(blocked_paths(5, 4, set()))

# --- 본문 2 ---
print(blocked_paths(5, 4, {(2, 2), (3, 3)}))
# 42

# --- 본문 3 ---
k = 4
blocked = {(x, y) for x in range(k + 1)
           for y in range(k + 1) if y > x}
print(blocked_paths(k, k, blocked))  # 14
