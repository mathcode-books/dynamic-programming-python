# -*- coding: utf-8 -*-
# 9.1 여행과 이동 경로
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def travel(cost, fee):
    dp = cost[0][:]
    prev = []
    for row in cost[1:]:
        nxt, par = [], []
        for j in range(len(dp)):
            vals = [dp[i]+fee*(i!=j)
                    for i in range(len(dp))]
            i = min(range(len(dp)), key=vals.__getitem__)
            nxt.append(row[j]+vals[i])
            par.append(i)
        dp = nxt
        prev.append(par)
    j = min(range(len(dp)), key=dp.__getitem__)
    value = dp[j]
    path = [j]
    for par in reversed(prev):
        j = par[j]
        path.append(j)
    return value, path[::-1]

c = [[3,6], [8,2], [3,5]]
print(travel(c,4))

# --- 본문 2 ---
from itertools import product

def trip_cost(c, fee, a):
    base = sum(c[t][j] for t,j in enumerate(a))
    changes = sum(a[t]!=a[t-1]
                  for t in range(1,len(a)))
    return base + fee*changes

v, path = travel(c,4)
assert trip_cost(c,4,path) == v
assert v == min(trip_cost(c,4,a)
                for a in product(range(2),repeat=3))

# --- 본문 3 ---
def travel_limited(cost, time, fee, H):
    inf = float('inf')
    k = len(cost[0])
    dp = [[inf]*(H+1) for _ in range(k)]
    for j in range(k):
        if time[0][j] <= H:
            dp[j][time[0][j]] = cost[0][j]
    for t in range(1,len(cost)):
        nxt = [[inf]*(H+1) for _ in range(k)]
        for i in range(k):
            for h in range(H+1):
                for j in range(k):
                    s = h + time[t][j]
                    if s <= H:
                        v = dp[i][h]+cost[t][j]+fee*(i!=j)
                        nxt[j][s] = min(nxt[j][s],v)
        dp = nxt
    return min(min(row) for row in dp)

times = [[3,1],[2,4],[3,1]]
print([travel_limited(c,times,4,H) for H in range(3,7)])
