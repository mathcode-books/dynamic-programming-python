# -*- coding: utf-8 -*-
# 9.4 일정 계획
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def previous_slow(jobs,rest=0):
    p=[]
    for i,(_,s,e,r) in enumerate(jobs):
        last=0
        for j in range(i):
            if jobs[j][2]+rest<=s:
                last=j+1
        p.append(last)
    return p

jobs=[('A',1,3,5),('B',2,5,8),('C',3,6,6),
      ('D',5,7,5),('E',6,9,9),('F',7,10,8)]
print(previous_slow(jobs))

# --- 본문 2 ---
from bisect import bisect_right

def schedule(jobs,rest=0):
    jobs = sorted(jobs,key=lambda a:a[2])
    ends = [e for _,s,e,r in jobs]
    dp=[0]
    prev=[]
    for i,(_,s,e,r) in enumerate(jobs):
        p=bisect_right(ends,s-rest,0,i)
        prev.append(p)
        dp.append(max(dp[-1],r+dp[p]))
    i=len(jobs)
    chosen=[]
    while i>0:
        if dp[i]==dp[i-1]:
            i-=1
        else:
            chosen.append(jobs[i-1][0])
            i=prev[i-1]
    return dp[-1],chosen[::-1]

print(schedule(jobs))
print(schedule(jobs,rest=1))

# --- 본문 3 ---
def schedule_exact(jobs,K,rest=0):
    jobs=sorted(jobs,key=lambda a:a[2])
    p=previous_slow(jobs,rest)
    neg=float('-inf')
    dp=[[0]+[neg]*K for _ in range(len(jobs)+1)]
    for i,(_,s,e,r) in enumerate(jobs,1):
        for k in range(1,K+1):
            dp[i][k]=max(dp[i-1][k],r+dp[p[i-1]][k-1])
    return dp[-1][K]

print([schedule_exact(jobs,k) for k in range(5)])
