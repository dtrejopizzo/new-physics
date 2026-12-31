from fractions import Fraction as F
from itertools import combinations
n=6
pairs=list(combinations(range(n),2))
I=[[F(i==j) for j in range(n)] for i in range(n)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def wedge(x,y):return [x[i]*y[j]-x[j]*y[i] for i,j in pairs]
def frame(a,b):
    M=I[:]
    M[0]=[a,b,0,0,0,0]
    M[1]=[-b,a,0,0,0,0]
    return M
A=frame(F(3,5),F(4,5))
B=frame(F(5,13),F(12,13))
def check(U,V):
    rows=[wedge(x,y) for x in U for y in V]
    cols=list(zip(*rows))
    assert all(dot(x,y)==2*(i==j) for i,x in enumerate(cols) for j,y in enumerate(cols))
    return sum((row[0]**4/dot(row,row) if dot(row,row) else 0) for row in rows)/2
# Rotate a different coordinate so the two test frames genuinely differ
B=[r[:1]+r[2:3]+r[1:2]+r[3:] for r in B]
aa,ab,bb=check(A,A),check(A,B),check(B,B)
assert aa+bb!=2*ab
for L in (1,2,5,9):
    from math import comb
    avg=sum(F(comb(L,k),2**L)*(k*k*aa+2*k*(L-k)*ab+(L-k)**2*bb)/L**2 for k in range(L+1))
    assert avg==F(L-1,L)*(aa+2*ab+bb)/4+(aa+bb)/(2*L)
    assert F(2*comb(L,2),L**2)==1-F(1,L)
print('ordered wedge resolutions and sampling checked',aa,ab,bb)
assert 199*F(1,112*178)<F(1,100)
print('additive ratio error below 1/100 at',36*178,'ports')
assert F(52882,50243)*(1-F(1,21))>1
print('21-bin retention exceeds passive for the 1480 example')

