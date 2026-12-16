# -*- coding: utf-8 -*-
# 3.2 재귀함수와 중복 계산
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(5))
print(fib(10))

# --- 본문 2 ---
def fib_trace(n, depth=0):
    print("  " * depth + f"fib({n})")
    if n <= 1:
        return n
    return (fib_trace(n - 1, depth + 1)
            + fib_trace(n - 2, depth + 1))

print("result:", fib_trace(3))

# --- 본문 3 ---
def fib_count(n, calls):
    calls[n] += 1
    if n <= 1:
        return n
    return (fib_count(n - 1, calls)
            + fib_count(n - 2, calls))

n = 5
calls = [0] * (n + 1)
print("value:", fib_count(n, calls))
print("calls:", calls)
print("total:", sum(calls))

# --- 본문 4 ---
def call_total(n):
    r = [1] * (n + 1)
    for i in range(2, n + 1):
        r[i] = 1 + r[i - 1] + r[i - 2]
    return r[n]

for n in [5, 10, 20, 30]:
    print(n, call_total(n))

# --- 본문 5 ---
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
