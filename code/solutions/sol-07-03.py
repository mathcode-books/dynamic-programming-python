# -*- coding: utf-8 -*-
# 07-03 단계마다 규칙이 달라지는 수열
# 본문 코드: 위에서 아래로 실행

from fractions import Fraction

def sequence(u, n=5):
    a = [u]
    for t in range(1, n):
        if t % 2:
            a.append(a[-1]+2)
        else:
            a.append(abs(a[-1]-3))
    return a

roots = [Fraction(k, 2) for k in (-1,1,3,5)]
for u in roots:
    assert sequence(u)[-1] == Fraction(1,2)
print([str(u) for u in roots])


from collections import defaultdict
def stage_count(n, target):
    dp = {(0, 0): 1}
    for t in range(1, n+1):
        big = 2 if t % 2 else 3
        nxt = defaultdict(int)
        for (s, last), count in dp.items():
            if s+1 <= target:
                nxt[s+1, 0] += count
            if last == 0 and s+big <= target:
                nxt[s+big, 1] += count
        dp = dict(nxt)
    return dp.get((target, 0), 0) + dp.get((target, 1), 0)
print(stage_count(5, 9))

# 연습문제 정답 검산
assert sequence(0)==[0,2,1,3,0]
assert sequence(0)[-1]==sequence(2)[-1]==0
for u in (Fraction(k,20) for k in range(-100,101)):
    a=sequence(u)
    assert (a[-1]==0)==(u in (0,2))
    assert (a[2]>=1 and a[4]<=Fraction(1,2)) == (-Fraction(1,2)<=u<=0 or 2<=u<=Fraction(5,2))
assert stage_count(5,7)==5
print('Exercises 1–4: verified')
