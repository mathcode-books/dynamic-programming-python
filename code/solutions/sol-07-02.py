# -*- coding: utf-8 -*-
# 07-02 점화식의 역방향 추적
# 본문 코드: 위에서 아래로 실행

def f(x):
    if x % 3 == 0:
        return x//3
    if x % 3 == 1:
        return x+2
    return 2*x+1

def pre(y):
    candidates = {3*y}
    if y > 2 and (y-2) % 3 == 1:
        candidates.add(y-2)
    if y % 2 == 1:
        x = (y-1)//2
        if x > 0 and x % 3 == 2:
            candidates.add(x)
    return candidates

def back(target, steps):
    s = set(target)
    for _ in range(steps):
        s = {x for y in s for x in pre(y)}
    return s

print(sorted(back({6}, 3)))
assert back({3,5}, 3) == {1,4,9,18,21,25,39,43,81,135}


from functools import lru_cache

@lru_cache(maxsize=None)
def exact_steps(r, x):
    if r == 0:
        return int(x == 1)
    if x == 1:
        return 0
    total = exact_steps(r-1, x-1)
    if x % 2 == 0:
        total += exact_steps(r-1, x//2)
    return total

print([exact_steps(r, 10) for r in range(10)])

# 연습문제 정답 검산
assert pre(3)=={1,9} and pre(5)=={2,15}
assert back({6},2)=={12,16,54}
s=back({3,5},3)
assert len(s)==10 and sum(s)==376
assert exact_steps(3,8)==2
print('Exercises 1–4: verified')
