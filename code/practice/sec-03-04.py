# -*- coding: utf-8 -*-
# 3.4 표 채우기와 Bottom-up 방식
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
