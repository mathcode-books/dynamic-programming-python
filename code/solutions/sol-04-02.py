# -*- coding: utf-8 -*-
# 4.2 제약조건이 있는 경로 — 해설(본문 포함)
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

# --- 해설 1 ---
print(blocked_paths(4, 3, {(2, 1)}))  # 17

# --- 해설 2 ---
print(blocked_paths(5, 4, {(1, 1), (3, 2)}))
# 32

# --- 해설 3 ---
k = 5
blocked = {(x, y) for x in range(k + 1)
           for y in range(k + 1) if y > x}
print(blocked_paths(k, k, blocked))  # 42

# --- 해설 4 ---
blocked = {(x, y) for x in range(6)
           for y in range(6) if y >= x}
blocked.discard((0, 0))
blocked.discard((5, 5))
print(blocked_paths(5, 5, blocked))  # 14

# --- 해설 5 ---
print(blocked_paths(5, 4, {(2, 0), (0, 2)}))
# 70
