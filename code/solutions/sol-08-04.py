# -*- coding: utf-8 -*-
# 08-04 분배 문제와 이웃 조건
# 본문 코드: 위에서 아래로 실행

from collections import Counter
from itertools import product

def shelves(n,total,zeros,circle=False):
    # n >= 1; total and zeros are nonnegative integers.
    result = []
    for f in range(4):
        dp = Counter()
        if f <= total and int(f==0) <= zeros:
            dp[f,int(f==0),f] = 1
        for _ in range(1,n):
            nxt = Counter()
            for (s,z,l),v in dp.items():
                for q in range(4):
                    if abs(q-l)<=1 and s+q<=total and z+(q==0)<=zeros:
                        nxt[s+q,z+(q==0),q] += v
            dp = nxt
        result.append(sum(v for (s,z,l),v in dp.items()
                          if s==total and z==zeros
                          and (not circle or abs(l-f)<=1)))
    return result

print(shelves(5,5,1),sum(shelves(5,5,1)))


def brute_shelves(n,total,zeros,circle=False):
    counts = Counter()
    for a in product(range(4),repeat=n):
        if sum(a)!=total or a.count(0)!=zeros:
            continue
        if any(abs(x-y)>1 for x,y in zip(a,a[1:])):
            continue
        if circle and abs(a[-1]-a[0])>1:
            continue
        counts[a[0]] += 1
    return [counts[i] for i in range(4)]

assert shelves(5,5,1) == brute_shelves(5,5,1)


print(shelves(5,5,1,True),sum(shelves(5,5,1,True)))
assert shelves(5,5,1,True) == brute_shelves(5,5,1,True)
assert shelves(7,9,2) == brute_shelves(7,9,2) == [8,3,5,5]
assert shelves(7,9,2,True) == brute_shelves(7,9,2,True) == [2,2,2,1]

# 연습문제 정답 검산
assert sum(shelves(4,4,1))==sum(brute_shelves(4,4,1))==6
assert sum(shelves(3,3,1))==sum(brute_shelves(3,3,1))==2
assert sum(shelves(3,3,1,True))==sum(brute_shelves(3,3,1,True))==0
assert shelves(7,9,2)==[8,3,5,5]
assert shelves(7,9,2,True)==[2,2,2,1]
assert shelves(6,6,2)==brute_shelves(6,6,2)==[5,2,5,0]
assert shelves(6,6,2,True)==brute_shelves(6,6,2,True)==[2,2,2,0]
print('Exercises 1–4: verified')
