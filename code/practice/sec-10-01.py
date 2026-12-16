# -*- coding: utf-8 -*-
# 10.1 DP가 적용되는 문제의 특징
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def workdays(r):
    dp=[0,max(0,r[0])] if r else [0]
    for x in r[1:]: dp.append(max(dp[-1],dp[-2]+x))
    i=len(r); days=[]
    while i>0:
        if dp[i]==dp[i-1]: i-=1
        else: days.append(i); i-=2
    return dp[-1],days[::-1]
print(workdays([6,4,8,3,9,5,7,4]))
assert workdays([6,4,8,3,9,5,7,4])==(30,[1,3,5,7])

# --- 본문 2 ---
def exact_days(r, K):
    if K < 0:
        raise ValueError("negative count")
    neg = float('-inf')
    dp = [[neg]*(K+1) for _ in range(len(r)+1)]
    dp[0][0] = 0
    for i, v in enumerate(r, 1):
        dp[i][0] = 0
        for k in range(1, K+1):
            take = v + dp[max(0,i-2)][k-1]
            dp[i][k] = max(dp[i-1][k], take)
    return dp[-1][K]
assert exact_days([6,4,8,3,9,5,7,4],2)==17
assert exact_days([-3,-5],1)==-3
assert exact_days([1,2],2)==float('-inf')

# --- 본문 3 ---
from itertools import product

def brute_days(r):
    best = 0
    for a in product((0,1), repeat=len(r)):
        if any(x and y for x,y in zip(a,a[1:])):
            continue
        best = max(best, sum(x*y for x,y in zip(a,r)))
    return best
for r0 in [[], [-2], [6,10,6], [6,4,8,3,9,5,7,4]]:
    v, days = workdays(r0)
    assert v == brute_days(r0)
    assert sum(r0[i-1] for i in days) == v
    assert all(j-i>1 for i,j in zip(days,days[1:]))
