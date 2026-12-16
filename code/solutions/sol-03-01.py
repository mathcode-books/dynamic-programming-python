# -*- coding: utf-8 -*-
# 3.1 변수, 리스트, 반복문과 함수 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
a = 0
b = 1
c = a + b
print(c)

# --- 본문 2 ---
f = [0, 1, 1, 2, 3, 5]
print(f[0])
print(f[5])

# --- 본문 3 ---
f = [0] * 5
f[0] = 0
f[1] = 1
print(f)

# --- 본문 4 ---
for i in range(2, 6):
    print(i)

# --- 본문 5 ---
f = [0] * 20
f[0] = 0
f[1] = 1

for i in range(2, 20):
    f[i] = f[i - 1] + f[i - 2]

print(f)

# --- 본문 6 ---
def fibonacci(count):
    f = [0] * count
    if count >= 2:
        f[1] = 1

    for i in range(2, count):
        f[i] = f[i - 1] + f[i - 2]

    return f

print(fibonacci(6))
print(fibonacci(20)[19])

# --- 본문 7 ---
a = [0] * 6
a[0] = 2
for i in range(1, 6):
    a[i] = a[i - 1] + 3
print(a)
print(a[4])

# --- 해설 1 ---
def coin_count(amount):
    dp = [0] * (amount + 1)
    dp[0] = 1

    for n in range(1, amount + 1):
        if n >= 2:
            dp[n] += dp[n - 2]
        if n >= 3:
            dp[n] += dp[n - 3]
    return dp

print(coin_count(12))
