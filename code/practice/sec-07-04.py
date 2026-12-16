# -*- coding: utf-8 -*-
# 07-04 여러 조건을 동시에 만족시키는 수열
# 본문 코드: 위에서 아래로 실행

E = {3,5}

def g(x):
    return x//3 if x % 3 == 0 else x+1

def first_back(steps):
    s = set(E)
    for _ in range(steps):
        s = {x for y in s for x in (3*y,y-1)
             if x >= 0 and g(x) == y} - E
    return s

print(sorted(first_back(2)))
print(sorted(first_back(3)))


def first_hit(limit, n):
    dp = [1] + [0]*(limit-1)
    hits = [0]
    for t in range(n):
        nxt, h = [0]*limit, 0
        for x, count in enumerate(dp):
            for d in (-1, 1, 2):
                z = x+d
                if z == limit:
                    h += count
                elif 0 <= z < limit:
                    nxt[z] += count
        hits.append(h)
        dp = nxt
    return hits

h = first_hit(4, 4)
print(h, sum(h))
