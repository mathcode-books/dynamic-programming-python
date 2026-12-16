# -*- coding: utf-8 -*-
# 7.5 수열과 이산 최적화의 연결 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def nonadj(a):
    v = [0, max(0,a[0])] if a else [0]
    for x in a[1:]:
        v.append(max(v[-1],v[-2]+x))
    return v

def operations(n):
    d = [0]*(n+1)
    v = [0]*(n+1)
    d[1] = 1
    for x in range(2,n+1):
        d[x], v[x] = d[x-1], v[x-1]+1
        if x%2==0:
            d[x] += d[x//2]
            v[x] = min(v[x],v[x//2]+1)
    return d[n],v[n]
print(nonadj([4,7,2,9,5,8]))
print(operations(10))
assert nonadj([4,7,2,9,5,8])[-1]==24

# --- 본문 2 ---
def choose_nonadj(a):
    v = nonadj(a)
    chosen, i = [], len(a)
    while i > 0:
        if v[i] == v[i-1]:
            i -= 1
        else:
            chosen.append(i)
            i -= 2
    return v[-1], chosen[::-1]

print(choose_nonadj([4,7,2,9,5,8]))

# --- 본문 3 ---
def exact_nonadj(a, k):
    n = len(a)
    neg = float('-inf')
    dp = [[neg]*(k+1) for _ in range(n+1)]
    for i in range(n+1):
        dp[i][0] = 0
    if n and k:
        dp[1][1] = a[0]
    for i in range(2, n+1):
        for j in range(1, k+1):
            dp[i][j] = max(dp[i-1][j],
                           a[i-1]+dp[i-2][j-1])
    return dp[n][k]

print(exact_nonadj([4,7,2,9,5,8], 2))
print(exact_nonadj([4,7,2,9,5,8], 4))

# --- 해설 1 ---
print(exact_nonadj([-2,-5,-1], 2))
print(exact_nonadj([-2,-5,-1], 3))
