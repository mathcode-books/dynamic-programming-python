# -*- coding: utf-8 -*-
# 10.5 종합 프로젝트 — 해설(본문 포함)
# 위에서부터 순서대로 실행하세요.

# --- 본문 1 ---
from itertools import product

def plan(cost,reward,B):
    if len(cost) != len(reward):
        raise ValueError("length mismatch")
    if not isinstance(B, int) or B < 0:
        raise ValueError("invalid budget")
    if any(not isinstance(c, int) or c < 0
           for c in cost):
        raise ValueError("invalid cost")
    dp={(0,0):0}; parents=[]
    for c,r in zip(cost,reward):
        nxt={}; par={}
        for (b,l),v in dp.items():
            for a in (0,1):
                if a and (l==2 or b+c>B): continue
                state=(b+c*a,l+1 if a else 0)
                value=v+r*a
                if state not in nxt or value>nxt[state]:
                    nxt[state]=value; par[state]=((b,l),a)
        dp=nxt; parents.append(par)
    state=max(dp,key=dp.__getitem__); value=dp[state]
    acts=[]
    for par in reversed(parents):
        state,a=par[state]; acts.append(a)
    return value,acts[::-1]
c=[2,1,3,2,2,1,3]; r=[5,3,8,6,7,4,9]
v,a=plan(c,r,7)
print(v,a,sum(x*y for x,y in zip(c,a)))
valid=[x for x in product((0,1),repeat=7)
       if sum(i*j for i,j in zip(c,x))<=7
       and all(sum(x[t:t+3])<3 for t in range(5))]
assert len(a)==len(c)
assert tuple(a) in valid
assert v==sum(i*j for i,j in zip(r,a))
assert v==max(sum(i*j for i,j in zip(r,x)) for x in valid)
print('verified',len(valid))

# --- 본문 2 ---
def extended_plan(cost,reward,B,L,K=None,setup=0):
    if len(cost)!=len(reward):
        raise ValueError("length mismatch")
    params=[B,L,setup]+list(cost)
    if K is not None: params.append(K)
    if any(not isinstance(x,int) or x<0 for x in params):
        raise ValueError("invalid integer parameter")
    dp={(0,0,0):0}; parents=[]
    for c,r in zip(cost,reward):
        nxt={}; par={}
        for (b,l,k),v in dp.items():
            for a in (0,1):
                if a and l>=L: continue
                extra=a*(c+setup*(l==0))
                t=b+extra; h=k+a
                if t>B or (K is not None and h>K):
                    continue
                state=(t,l+1 if a else 0,h)
                value=v+a*r
                if value>nxt.get(state,float('-inf')):
                    nxt[state]=value
                    par[state]=((b,l,k),a)
        dp=nxt; parents.append(par)
    end=[s for s in dp if K is None or s[2]==K]
    if not end: return float('-inf'),None
    state=max(end,key=dp.__getitem__); value=dp[state]
    acts=[]
    for par in reversed(parents):
        state,a=par[state]; acts.append(a)
    return value,acts[::-1]
assert extended_plan(c,r,7,1)[0]==21
assert extended_plan(c,r,7,3)[0]==23
assert extended_plan(c,r,7,2,3)[0]==22
assert extended_plan(c,r,7,2,setup=1)[0]==16
assert extended_plan(c,r,7,0,1)==(float('-inf'),None)
assert plan([],[],0)==(0,[])
assert plan([1],[-2],1)==(0,[0])
assert plan([0],[3],0)==(3,[1])
assert extended_plan(c,r,7,0)[0]==0

# --- 해설 1 ---
valid=[]
for a in product((0,1),repeat=len(c)):
    starts=sum(x and (i==0 or not a[i-1])
               for i,x in enumerate(a))
    cost=sum(x*y for x,y in zip(c,a))+starts
    if cost<=7 and all(sum(a[i:i+3])<=2
                      for i in range(len(a)-2)):
        valid.append(sum(x*y for x,y in zip(r,a)))
assert len(valid)==37 and max(valid)==16
