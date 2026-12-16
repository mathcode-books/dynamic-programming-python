# -*- coding: utf-8 -*-
# 3.4 표 채우기와 Bottom-up 방식 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def fib_tab(n):
    dp = [0] * (n + 1)
    if n >= 1:
        dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]

print(fib_tab(100))

# --- 본문 2 ---
dp = [0] * 6
dp[1] = 1
for i in range(5, 1, -1):
    dp[i] = dp[i - 1] + dp[i - 2]
print(dp)

# --- 본문 3 ---
def fib_rolling(n):
    if n == 0:
        return 0

    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b

    return b

print(fib_rolling(100))

# --- 본문 4 ---
a, b = 2, 3
a = b
b = a + b
print(a, b)  # 3 6

# --- 본문 5 ---
def count_coins(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    for j in range(1, n + 1):
        if j >= 2:
            dp[j] += dp[j - 2]
        if j >= 3:
            dp[j] += dp[j - 3]
    return dp[n]

print(count_coins(8))  # 4

# --- 해설 1 ---
for n in [0, 1, 50]:
    print(n, fib_tab(n), fib_rolling(n))
# 0 0 0
# 1 1 1
# 50 12586269025 12586269025

# --- 해설 2 ---
def trib_tab(n):
    dp = [0] * (n + 1)
    if n >= 1:
        dp[1] = 1
    if n >= 2:
        dp[2] = 1
    for i in range(3, n + 1):
        dp[i] = dp[i-1] + dp[i-2] + dp[i-3]
    return dp[n]

print(trib_tab(10))  # 149

# --- 해설 3 ---
def trib_rolling(n):
    if n <= 2:
        return [0, 1, 1][n]
    a, b, c = 0, 1, 1
    for i in range(3, n + 1):
        a, b, c = b, c, a + b + c
    return c

print(trib_rolling(10))  # 149
