# -*- coding: utf-8 -*-
# 08-03 상태 압축과 조건부확률
# 본문 코드: 위에서 아래로 실행

from collections import Counter
from fractions import Fraction
from itertools import product

commands = [(0,0),(1,1),(2,0),(2,1)]

def track(n, mod=3):
    dp = Counter({(0,0):1})
    for _ in range(n):
        nxt = Counter()
        for (s,k),count in dp.items():
            for u,v in commands:
                z = s+u
                if mod is not None:
                    z %= mod
                nxt[z,k+v] += count
        dp = nxt
    return dp

def conditional(dp, target, k):
    den = sum(v for (s,j),v in dp.items() if s==target)
    if den == 0:
        raise ValueError('undefined conditional probability')
    return Fraction(dp[target,k],den)

dp = track(3)
print([dp[0,k] for k in range(4)])
print(conditional(dp,0,2))


exact = track(3,None)
print([exact[4,k] for k in range(4)])
print(conditional(exact,4,2))

for n,mod in [(3,3),(3,None),(4,None)]:
    brute = Counter()
    for seq in product(commands,repeat=n):
        s = sum(u for u,v in seq)
        k = sum(v for u,v in seq)
        if mod is not None:
            s %= mod
        brute[s,k] += 1
    assert track(n,mod) == brute
