# -*- coding: utf-8 -*-
# 10.3 상태 압축과 메모리 압축
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from math import comb

def grid_rolling(m,n):
    dp=[1]*(m+1)
    for _ in range(n):
        for x in range(1,m+1): dp[x]+=dp[x-1]
    return dp[m]

def bag_rolling(items,W):
    dp=[0]*(W+1)
    for wi,vi in items:
        for w in range(W,wi-1,-1):
            dp[w]=max(dp[w],vi+dp[w-wi])
    return dp
print(grid_rolling(5,4))
print(bag_rolling([(1,2),(3,5),(4,7),(5,9)],7))
assert grid_rolling(5,4)==comb(9,4)
assert bag_rolling([(2,3)],4)[4]==3

# --- 본문 2 ---
def unbounded_rolling(items,W):
    dp=[0]*(W+1)
    for wi,vi in items:
        if wi<=0:
            raise ValueError("weight must be positive")
        for w in range(wi,W+1):
            dp[w]=max(dp[w],vi+dp[w-wi])
    return dp
assert unbounded_rolling([(2,3)],4)==[0,0,3,3,6]
assert bag_rolling([(2,3)],4)==[0,0,3,3,3]

# --- 본문 3 ---
def blocked_rolling(m,n,blocked):
    dp=[0]*(m+1)
    dp[0]=1
    for y in range(n+1):
        for x in range(m+1):
            if (x,y) in blocked:
                dp[x]=0
            elif x>0:
                dp[x]+=dp[x-1]
    return dp[m]
assert blocked_rolling(5,4,{(2,2),(3,1)})==26
assert blocked_rolling(3,0,{(1,0)})==0
assert blocked_rolling(0,0,{(0,0)})==0
