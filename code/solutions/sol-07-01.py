# -*- coding: utf-8 -*-
# 7.1 수열의 귀납적 정의와 상태 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from collections import defaultdict

def f(x):
    return x//2 if x%2==0 else x+1

dp = {x:{x} for x in range(1,11)}
for t in range(1,5):
    nxt = defaultdict(set)
    for x, starts in dp.items():
        nxt[f(x)].update(starts)
    dp = dict(nxt)
print(sorted(dp.get(1,set())))
print(len(dp.get(1,set())))
assert sum(map(len,dp.values()))==10

# --- 본문 2 ---
from functools import lru_cache

@lru_cache(maxsize=None)
def reaches(r, x):
    if r == 0:
        return int(x == 1)
    return reaches(r-1, f(x))

starts = [x for x in range(1, 11)
          if reaches(4, x)]
print(starts)
assert starts == [1, 4, 6, 7]

# --- 해설 1 ---
print([x for x in range(1, 11) if reaches(3, x)])
print([x for x in range(1, 11) if reaches(4, x)])
