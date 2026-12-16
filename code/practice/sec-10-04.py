# -*- coding: utf-8 -*-
# 10.4 새로운 분야의 동적 계획법
# Execute in order. Generated from the book source.

# --- 본문 1 ---
def edit(a,b):
    dp=[list(range(len(b)+1))]
    for i,x in enumerate(a,1):
        row=[i]
        for j,y in enumerate(b,1):
            row.append(min(dp[-1][j]+1,row[-1]+1,
                           dp[-1][j-1]+(x!=y)))
        dp.append(row)
    return dp
for row in edit('CAT','CUTS'): print(row)
assert edit('CAT','CUTS')[-1][-1]==2

# --- 본문 2 ---
def alignment(a,b):
    dp=edit(a,b)
    i,j=len(a),len(b)
    pairs=[]
    while i or j:
        if i and j and dp[i][j]==(
                dp[i-1][j-1]+(a[i-1]!=b[j-1])):
            pairs.append((a[i-1],b[j-1]))
            i-=1; j-=1
        elif i and dp[i][j]==dp[i-1][j]+1:
            pairs.append((a[i-1],'')); i-=1
        else:
            pairs.append(('',b[j-1])); j-=1
    return dp[-1][-1], pairs[::-1]
v,pairs=alignment('CAT','CUTS')
print(v,pairs)
assert ''.join(x for x,y in pairs)=='CAT'
assert ''.join(y for x,y in pairs)=='CUTS'
assert sum(x!=y for x,y in pairs)==v

# --- 본문 3 ---
def weighted_edit(a,b,ins=1,delete=1,sub=1):
    if min(ins,delete,sub)<0:
        raise ValueError("negative cost")
    prev=[j*ins for j in range(len(b)+1)]
    for i,x in enumerate(a,1):
        row=[i*delete]
        for j,y in enumerate(b,1):
            row.append(min(prev[j]+delete,
                           row[-1]+ins,
                           prev[j-1]+sub*(x!=y)))
        prev=row
    return prev[-1]
assert weighted_edit('CAT','CUTS',sub=3)==3
assert weighted_edit('','ABC',ins=2)==6
assert weighted_edit('ABC','',delete=3)==9
