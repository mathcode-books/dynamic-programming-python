# -*- coding: utf-8 -*-
# 08-02 반복 시행과 상태전이
# 본문 코드: 위에서 아래로 실행

from collections import Counter
from math import comb
from fractions import Fraction

def lamps(m, h, n):
    dp = Counter({h: 1})
    rows = [tuple(dp[k] for k in range(m+1))]
    for _ in range(n):
        nxt = Counter()
        for k, v in dp.items():
            transitions = [(k+2, comb(m-k,2)),
                           (k-1, k*(m-k)),
                           (k-2, comb(k,2))]
            for z, w in transitions:
                if w:
                    nxt[z] += v*w
        dp = nxt
        rows.append(tuple(dp[k] for k in range(m+1)))
    return rows

rows = lamps(4,1,3)
for row in rows:
    print(row)
print(Fraction(rows[-1][3], 6**3))


from itertools import combinations, product

def full_lamps(initial, n):
    m = len(initial)
    pairs = list(combinations(range(m),2))
    dp = Counter({tuple(initial): 1})
    for _ in range(n):
        nxt = Counter()
        for state, v in dp.items():
            for i,j in pairs:
                a = list(state)
                a[i] = a[j] = int(a[i]==a[j]==0)
                nxt[tuple(a)] += v
        dp = nxt
    return dp

def count_distribution(dp, m):
    row = [0]*(m+1)
    for a,v in dp.items():
        row[sum(a)] += v
    return tuple(row)

assert count_distribution(full_lamps([1,0,0,0],3),4) == rows[-1]
assert count_distribution(full_lamps([1,1,0,0,0],3),5) == lamps(5,2,3)[-1]


def group_lamps(m1,m2,h1,h2,n):
    dp = Counter({(h1,h2): 1})
    for _ in range(n):
        nxt = Counter()
        for (u,v), count in dp.items():
            for k,m,g in [(u,m1,0),(v,m2,1)]:
                for z,w in [(k+2,comb(m-k,2)),
                            (k-1,k*(m-k)),(k-2,comb(k,2))]:
                    if w:
                        state = (z,v) if g==0 else (u,z)
                        nxt[state] += count*w
            for a,b in product((0,1),repeat=2):
                w = (u if a else m1-u)*(v if b else m2-v)
                if w:
                    on = int(a==b==0)
                    nxt[u+on-a,v+on-b] += count*w
        dp = nxt
    return dp

groups = group_lamps(2,2,1,0,2)
assert groups[2,0] == full_lamps([1,0,0,0],2)[1,1,0,0] == 5
print(Fraction(groups[2,0],6**2))

# 연습문제 정답 검산
assert lamps(4,2,1)[-1]==(1,4,0,0,1)
assert lamps(4,1,2)[-1][2]==27
assert sum(lamps(5,2,3)[-1][4:])==132
assert lamps(4,2,2)[-1][2]==12
assert group_lamps(2,2,1,1,2)[2,0]==full_lamps([1,0,1,0],2)[1,1,0,0]==2
# Every small group state agrees with full-layout DP.
for m1,m2 in [(1,1),(1,2),(2,2),(2,3)]:
    for h1,h2 in product(range(m1+1),range(m2+1)):
        initial=[1]*h1+[0]*(m1-h1)+[1]*h2+[0]*(m2-h2)
        for n in range(4):
            full=full_lamps(initial,n)
            grouped=Counter()
            for a,v in full.items():
                grouped[sum(a[:m1]),sum(a[m1:])]+=v
            assert group_lamps(m1,m2,h1,h2,n)==grouped
print('Exercises 1–4 and group DP: verified')
