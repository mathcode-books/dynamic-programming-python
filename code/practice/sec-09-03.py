# -*- coding: utf-8 -*-
# 9.3 예산과 자원 배분
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def budget(groups,B):
    dp = [0]*(B+1)
    for group in groups:
        dp = [max((v+dp[b-c] for c,v in group if c<=b),
                  default=float('-inf'))
              for b in range(B+1)]
    return dp

G = [[(0,0),(2,5),(4,8)], [(0,0),(3,7),(5,11)],
     [(0,0),(2,4),(4,10)]]
print(budget(G,7))

# --- 본문 2 ---
def budget_plan(groups,B,exact=False):
    neg = float('-inf')
    rows = [[0]+[neg]*B if exact else [0]*(B+1)]
    for group in groups:
        old = rows[-1]
        rows.append([max((v+old[b-c] for c,v in group
                          if c<=b), default=neg)
                     for b in range(B+1)])
    value = rows[-1][B]
    if value==neg:
        return neg,None
    b=B
    path=[]
    for i in range(len(groups),0,-1):
        for c,v in groups[i-1]:
            if c<=b and v+rows[i-1][b-c]==rows[i][b]:
                path.append((c,v))
                b-=c
                break
    return value,path[::-1]

print(budget_plan(G,7))
print(budget_plan(G,1,exact=True))

# --- 본문 3 ---
def budget_two(groups,B,H):
    dp = [[0]*(H+1) for _ in range(B+1)]
    for group in groups:
        nxt = [[float('-inf')]*(H+1) for _ in range(B+1)]
        for b in range(B+1):
            for h in range(H+1):
                for c,l,v in group:
                    if c<=b and l<=h:
                        nxt[b][h] = max(nxt[b][h],
                                       v+dp[b-c][h-l])
        dp = nxt
    return dp[B][H]

L = [[(0,0,0),(2,1,5),(4,2,8)],
     [(0,0,0),(3,2,7),(5,4,11)],
     [(0,0,0),(2,1,4),(4,3,10)]]
print([budget_two(L,7,h) for h in range(2,6)])
