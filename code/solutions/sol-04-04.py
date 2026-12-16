# -*- coding: utf-8 -*-
# 4.4 정수의 분할과 분배 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def distribute(total, caps):
    m = len(caps)
    dp = [[0] * (total + 1) for _ in range(m + 1)]
    dp[0][0] = 1
    for i in range(1, m + 1):
        cap = caps[i - 1]
        for s in range(total + 1):
            for k in range(min(cap, s) + 1):
                dp[i][s] += dp[i - 1][s - k]
    return dp[m][total]

print(distribute(12, [4, 4, 4, 4]))  # 35
print(distribute(6, [2, 3, 4]))      # 9

# --- 본문 2 ---
def partitions(n, limit):
    limit = min(n, limit)
    dp = [[0] * (n + 1) for _ in range(limit + 1)]
    dp[0][0] = 1
    for j in range(1, limit + 1):
        dp[j][0] = 1
        for s in range(1, n + 1):
            dp[j][s] = dp[j - 1][s]
            if s >= j:
                dp[j][s] += dp[j][s - j]
    return dp[limit][n]

print(partitions(7, 3))  # 8
print(partitions(7, 7))  # 15

# --- 해설 1 ---
print(distribute(10, [3, 3, 3, 3]))  # 10

# --- 해설 2 ---
print(distribute(6, [2, 3, 4]))  # 9
print(distribute(3, [1, 2, 3]))  # 6

# --- 해설 3 ---
print(partitions(8, 4))                     # 15
print(partitions(8, 4) - partitions(8, 3))  # 5
print(partitions(4, 4))                     # 5
