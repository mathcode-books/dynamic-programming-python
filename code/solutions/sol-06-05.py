# -*- coding: utf-8 -*-
# 6.5 정확한 계산과 시뮬레이션 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from random import Random
from fractions import Fraction as F

def simulate(N, seed):
    if N <= 0:
        raise ValueError("N must be positive")
    rng = Random(seed)
    good = 0
    for _ in range(N):
        run = 0
        valid = True
        for _ in range(5):
            run = run+1 if rng.randrange(3)<2 else 0
            if run == 3:
                valid = False
        good += valid
    return good/N

# --- 본문 2 ---
exact = F(41,81)
print(float(exact))
for N in [100, 10000]:
    est = simulate(N, 2027)
    print(N, est, round(abs(est-float(exact)),6))

# --- 본문 3 ---
from itertools import product

def enumerate_success(n):
    good = 0
    for seq in product(range(3), repeat=n):
        word = ''.join('H' if x < 2 else 'T'
                       for x in seq)
        if 'HHH' not in word:
            good += 1
    return F(good, 3**n)

print(enumerate_success(5))
assert enumerate_success(5) == F(41,81)

# --- 해설 1 ---
print(F(51,100)-F(41,81))
print(round((1-10**-5)**1000, 5))
