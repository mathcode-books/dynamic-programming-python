# -*- coding: utf-8 -*-
# 10.2 좋은 상태변수와 나쁜 상태변수
# Execute in order. Generated from the book source.

# --- 본문 1 ---
from itertools import combinations

def marked_paths(m,n,marks,K):
    dp = [[[0]*(K+1) for x in range(m+1)] for y in range(n+1)]
    start = int((0,0) in marks)
    if start<=K: dp[0][0][start]=1
    for y in range(n+1):
        for x in range(m+1):
            if (x,y)==(0,0): continue
            z=int((x,y) in marks)
            for k in range(z,K+1):
                if x: dp[y][x][k]+=dp[y][x-1][k-z]
                if y: dp[y][x][k]+=dp[y-1][x][k-z]
    return dp[n][m]
M={(1,1),(2,1),(3,2)}
print(marked_paths(4,3,M,3))
print(marked_paths(4,3,M,2)[2])
assert sum(marked_paths(4,3,M,3))==35

# --- 본문 2 ---
def brute_marked(m,n,marks):
    out = [0]*(len(marks)+1)
    for up in combinations(range(m+n), n):
        x = y = 0
        k = int((0,0) in marks)
        for t in range(m+n):
            if t in up:
                y += 1
            else:
                x += 1
            k += int((x,y) in marks)
        out[k] += 1
    return out
assert brute_marked(4,3,M)==[5,10,12,8]
assert marked_paths(4,3,M,3)==brute_marked(4,3,M)

# --- 본문 3 ---
def at_least_paths(m,n,marks,K):
    dp = [[[0]*(K+1) for _ in range(m+1)]
          for _ in range(n+1)]
    dp[0][0][min(K,int((0,0) in marks))]=1
    for y in range(n+1):
        for x in range(m+1):
            for k,v in enumerate(dp[y][x]):
                for X,Y in [(x+1,y),(x,y+1)]:
                    if X<=m and Y<=n:
                        q=min(K,k+int((X,Y) in marks))
                        dp[Y][X][q]+=v
    return dp[n][m][K]
assert at_least_paths(4,3,M,2)==20
assert at_least_paths(4,3,M,0)==35
