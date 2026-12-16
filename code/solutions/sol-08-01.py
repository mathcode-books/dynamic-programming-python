# -*- coding: utf-8 -*-
# 08-01 대소관계와 경우의 수
# 본문 코드: 위에서 아래로 실행

def prefix_counts(N):
    A, B = [0]*(N+1), [0]*(N+1)
    for j in range(N+1):
        A[j] = (j+1)//2
        if j >= 2:
            A[j] += A[j-2]
        B[j] = A[j] + (B[j-1] if j else 0)
    return A, B

A, B = prefix_counts(6)
print(A)
print(B)


from itertools import product

def count_tuples(N, gap=0):
    if gap % 2:
        gap += 1
    if gap > N:
        return 0
    return prefix_counts(N-gap)[1][-1]

def brute_tuples(N, gap=0):
    return sum(a+b==c and a<b and d-c>=gap
               and (d-c)%2==0
               for a,b,c,d in product(range(N+1), repeat=4))

assert count_tuples(6) == brute_tuples(6) == 20
assert count_tuples(9,2) == brute_tuples(9,2) == 30
print(count_tuples(8,2))

# 연습문제 정답 검산
assert sum(a+b==5 and a<b and d>=5 and (d-5)%2==0 for a,b,d in product(range(7),repeat=3))==3
assert count_tuples(4)==brute_tuples(4)==8
assert count_tuples(9,2)==brute_tuples(9,2)==30
assert count_tuples(8,3)==brute_tuples(8,3)==8
print('Exercises 1–4: verified')
