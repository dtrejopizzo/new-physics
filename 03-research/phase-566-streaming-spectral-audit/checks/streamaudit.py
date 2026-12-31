from fractions import Fraction as F
from math import comb
m=2**55
def ways(j):
    return sum((-1)**r*comb(8,r)*comb(j-r*m+7,7) for r in range(j//m+1))
def carry(j):
    row=[1]+[0]*7
    for i in range(58):
        out=[0]*8
        for a,v in enumerate(row):
            for r in range(9 if i<55 else 1):
                if (a+r)%2==((j>>i)&1):
                    out[(a+r)//2]+=v*comb(8,r)
        row=out
    return row[0]
matrix=[]
for i in range(8):
    row=[]
    for j in range(8):
        x=i*m+j
        assert carry(x)==ways(x)
        row.append(F(ways(x)))
    matrix.append(row)
for j in range(8):
    pivot=matrix[j][j]
    assert pivot
    for i in range(j+1,8):
        scale=matrix[i][j]/pivot
        for k in range(j,8):
            matrix[i][k]-=scale*matrix[j][k]
print('cut rank',8)
assert 4*F(3201,100)/(8*1448)<F(12,1000)
assert (F(1,100)+F(1,4096))/63<F(17,100000)
assert F(17,100000)**2+F(3,10**9)+F(9,10**5)**2<F(1,4000)**2
eps=58*F(3,10**6)
loss=(F(1,4000)+eps)**2+F(3,10**7)
assert loss<F(5,10**7)
assert (F(55,10**6)+eps)**2<F(12,1000)
assert (1-F(12,1000))*F(204,10**6)-F(3,10**7)>F(8,40000)
print('clean flag ceiling ppb',int(loss*10**9)+1)
