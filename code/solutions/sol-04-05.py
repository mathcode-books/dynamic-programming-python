# -*- coding: utf-8 -*-
# 4.5 여러 상태변수를 이용한 계산 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from functools import lru_cache

@lru_cache(maxsize=None)
def count_arrangements(a, b, c, last):
    if a == b == c == 0:
        return 1
    total = 0
    if a > 0 and last != 0:
        total += count_arrangements(a-1, b, c, 0)
    if b > 0 and last != 1:
        total += count_arrangements(a, b-1, c, 1)
    if c > 0 and last != 2:
        total += count_arrangements(a, b, c-1, 2)
    return total

count_arrangements.cache_clear()
print(count_arrangements(4, 4, 3, 3))
print(count_arrangements.cache_info())

# --- 해설 1 ---
print(count_arrangements(2, 2, 1, 3))  # 12

# --- 해설 2 ---
from functools import lru_cache

@lru_cache(maxsize=None)
def end_c(a, b, c, last):
    if a == b == c == 0:
        return int(last == 2)
    total = 0
    if a > 0 and last != 0:
        total += end_c(a-1, b, c, 0)
    if b > 0 and last != 1:
        total += end_c(a, b-1, c, 1)
    if c > 0 and last != 2:
        total += end_c(a, b, c-1, 2)
    return total

print(end_c(1, 2, 2, 0))  # 4
print(end_c(3, 4, 3, 0))  # 48
