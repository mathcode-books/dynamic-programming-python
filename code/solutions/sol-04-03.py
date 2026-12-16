# -*- coding: utf-8 -*-
# 4.3 배열과 타일 채우기 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def domino(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    if n >= 1:
        dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

print(domino(10))  # 89

# --- 본문 2 ---
def domino_exact(n, k):
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(1, n + 1):
        for j in range(k + 1):
            dp[i][j] = dp[i - 1][j]
            if i >= 2 and j >= 1:
                dp[i][j] += dp[i - 2][j - 1]
    return dp[n][k]

print(domino_exact(8, 2))  # 15

# --- 본문 3 ---
def mixed_tiles(n):
    if n == 0:
        return 1
    a, b = 1, 1
    for i in range(2, n + 1):
        a, b = b, b + 2 * a
    return b

print(mixed_tiles(6))  # 43

# --- 해설 1 ---
print(domino(11), domino(10))  # 144 89
print(domino(12))              # 233

# --- 해설 2 ---
print(domino_exact(10, 3))  # 35

# --- 해설 3 ---
def square_exact(n, k):
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(1, n + 1):
        for j in range(k + 1):
            dp[i][j] = dp[i - 1][j]
            if i >= 2:
                dp[i][j] += dp[i - 2][j]
                if j >= 1:
                    dp[i][j] += dp[i - 2][j - 1]
    return dp[n][k]

print(square_exact(5, 1))  # 10
