# -*- coding: utf-8 -*-
# 9.5 생산 및 재고 계획
# 위에서부터 순서대로 실행하세요.

# --- 본문 1 ---
def production_table(d,c,Q,I,h=1,K=0):
    if len(d)!=len(c):
        raise ValueError("length mismatch")
    inf=float('inf')
    rows=[[0]+[inf]*I]
    parents=[]
    for demand,cost in zip(d,c):
        nxt=[inf]*(I+1)
        par=[None]*(I+1)
        for i,v in enumerate(rows[-1]):
            if v==inf:
                continue
            for q in range(Q+1):
                j=i+q-demand
                if not 0<=j<=I:
                    continue
                w=v+cost*q+h*j+K*(q>0)
                if w<nxt[j]:
                    nxt[j]=w
                    par[j]=(i,q)
        rows.append(nxt)
        parents.append(par)
    return rows,parents

# --- 본문 2 ---
def production(d,c,Q,I,h=1,K=0,end=0):
    rows,parents=production_table(d,c,Q,I,h,K)
    if not 0<=end<=I or rows[-1][end]==float('inf'):
        return float('inf'),None
    j=end
    plan=[]
    for par in reversed(parents):
        j,q=par[j]
        plan.append(q)
    return rows[-1][end],plan[::-1]

d=[2,3,1,3]; c=[2,5,3,4]
rows,_=production_table(d,c,4,3)
for row in rows[1:]:
    print(row)
print(production(d,c,4,3))

# --- 본문 3 ---
print(production(d,c,4,3,K=2))
print(production(d,c,4,3,end=1))
print(production(d,c,4,0))
