# -*- coding: utf-8 -*-
# 4.1 격자 경로와 파스칼의 삼각형 — 해설(본문 포함)
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def grid_paths(m, n):
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 1

    for y in range(n + 1):
        for x in range(m + 1):
            if x > 0:
                dp[y][x] += dp[y][x - 1]
            if y > 0:
                dp[y][x] += dp[y - 1][x]

    return dp[n][m]

print(grid_paths(5, 4))  # 126
print(grid_paths(0, 4))  # 1
print(grid_paths(0, 0))  # 1

# --- 본문 2 ---
def pascal(N):
    p = [[1]]
    for t in range(1, N + 1):
        row = [1] * (t + 1)
        for k in range(1, t):
            row[k] = p[t - 1][k - 1] + p[t - 1][k]
        p.append(row)
    return p

p = pascal(9)
print(p[9])
print(p[9][4])

# --- 해설 1 ---
print(grid_paths(6, 3))  # 84
assert grid_paths(6, 3) == 84

# --- 해설 2 ---
answer = (grid_paths(2, 1)
          * grid_paths(2, 2)
          * grid_paths(1, 1))
print(answer)  # 36
