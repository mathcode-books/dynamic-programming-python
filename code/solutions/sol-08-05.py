# -*- coding: utf-8 -*-
# 8.5 복합 조건의 확률 문제 — 해설(본문 포함)
# 위에서부터 순서대로 실행하세요.

# --- 본문 1 ---
from collections import defaultdict
from fractions import Fraction as F

def visits(n):
    dp = {(0,0):1}
    for _ in range(n):
        nxt = defaultdict(int)
        for (x,k),v in dp.items():
            for d in [-1,1]:
                y = x+d
                nxt[y,k+(y==0)] += v
        dp = nxt
    return dp

d = visits(6)
a = d[0,2]
b = sum(v for (x,k),v in d.items() if x==0)
print(a,b,F(a,b))
print(sorted((k,v) for (x,k),v in d.items() if x==0))
assert F(a,b)==F(2,5)

# --- 본문 2 ---
def weighted_visits(ps,lower=None,upper=None):
    dp = {(0,0):F(1)}
    for p in ps:
        nxt = defaultdict(F)
        for (x,k),v in dp.items():
            for d,w in [(1,p),(-1,1-p)]:
                y = x+d
                if lower is not None and y<lower:
                    continue
                if upper is not None and y>upper:
                    continue
                nxt[y,k+(y==0)] += w*v
        dp = nxt
    return dp

p = weighted_visits([F(1,2)]*6,lower=0)
num = p[0,2]
den = sum(v for (x,k),v in p.items() if x==0)
if den == 0:
    print('Conditional probability is undefined')
else:
    print(num,den,num/den)

# --- 본문 3 ---
from math import comb

def return_segments(m,nonnegative=False):
    f = [0] + [comb(2*j-2,j-1)//j
               for j in range(1,m+1)]
    if not nonnegative:
        f = [2*v for v in f]
    B = [[0]*(m+1) for _ in range(m+1)]
    B[0][0] = 1
    for t in range(1,m+1):
        for k in range(1,t+1):
            B[t][k] = sum(B[t-j][k-1]*f[j]
                          for j in range(1,t+1))
    return B[m]

print(return_segments(4,True))
print(return_segments(3))

# --- 해설 1 ---
p = weighted_visits([F(1,2)]*8,lower=0)
num = p[0,2]
den = sum(v for (x,k),v in p.items() if x==0)
assert num/den == F(5,14)
