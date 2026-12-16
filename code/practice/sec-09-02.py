# -*- coding: utf-8 -*-
# 9.2 제한된 시간의 배분
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def allocate(gains,T,min_hours=0):
    neg = float('-inf')
    dp = [0]+[neg]*T
    choices = []
    for g in gains:
        nxt,par = [],[]
        for t in range(T+1):
            cand = [h for h in range(min_hours,
                                    min(t,len(g)-1)+1)
                    if dp[t-h] != neg]
            if not cand:
                nxt.append(neg)
                par.append(None)
                continue
            h = max(cand, key=lambda h: g[h]+dp[t-h])
            nxt.append(g[h]+dp[t-h])
            par.append(h)
        dp = nxt
        choices.append(par)
    if dp[T]==neg:
        return neg,None
    t=T
    path=[]
    for par in reversed(choices):
        h=par[t]
        path.append(h)
        t-=h
    return dp[T],path[::-1]

g = [[0,5,9,12,15,17], [0,4,7,9,11,12],
     [0,6,10,13,15,16]]
print(allocate(g,10))
print(allocate(g,2,min_hours=1))

# --- 본문 2 ---
from itertools import product
v, a = allocate(g,10)
assert sum(a)==10 and all(0<=h<=5 for h in a)
assert sum(g[i][h] for i,h in enumerate(a))==v
best = [x for x in product(range(6),repeat=3)
        if sum(x)==10 and
        sum(g[i][h] for i,h in enumerate(x))==v]
print(best)

# --- 본문 3 ---
print(allocate([[0,1,10],[0,4,7]],2))
