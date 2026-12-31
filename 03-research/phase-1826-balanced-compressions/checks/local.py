from fractions import Fraction as F
from functools import lru_cache
alpha=F(43,25)
beta=F(71,25)
@lru_cache(None)
def value(x,y,odd):
    diag=[1,2,F(1,2)] if odd else [1,2,F(1,2),1,F(1,2),F(1,16)]
    n=len(diag)
    A=[[F(d*(i==j)) for j in range(n)]+[F(i==0)] for i,d in enumerate(diag)]
    for s,q in [(1,x),(-1,y)]:
        t=q/(1-q)
        for v,m in [([0,-s,0,-1,1,0],beta),([-s,-1,1,0,0,0],alpha),([0,0,-s,0,-1,1],4*beta)]:
            for i in range(n):
                for j in range(n):
                    A[i][j]+=t*v[i]*v[j]/m
    for i in range(n):
        assert A[i][i]>0
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(n):
            if i!=j:
                A[j]=[v-A[j][i]*u for v,u in zip(A[j],A[i])]
    return A[0][-1]
def mean(x,y):
    return (value(x,y,True)+value(x,y,False))/2
counts=[0,0,0,0]
def check(x,y,h):
    if x+h<=y:
        counts[0]+=1
    elif y>=F(4,5):
        assert alpha/4/F(4,5)<F(5,9)
        counts[1]+=1
    elif x>=F(3,5) and x+h<=F(31,32) and y+h<=F(1,8):
        counts[2]+=1
    elif mean(x,y)<=F(5,9)*(2-x-y-2*h):
        counts[3]+=1
    else:
        assert h>F(1,1024),(x,y,h)
        for i in (0,1):
            for j in (0,1):
                check(x+i*h/2,y+j*h/2,h/2)
x=F(4,5)
print('fractional',value(x,F(),False),value(x,F(),True),mean(x,F())*5/6,flush=True)
check(F(),F(),F(1))
print('leaves',counts)
assert mean(x,F())*5/6>F(5,9)
assert mean(F(1,2),F(1,2))==F(43,93)
# 5-copy centered projection on plus orbitals
P=[[F(i==j)-F(1,5) for j in range(5)] for i in range(5)]
assert all(sum(P[i][k]*P[k][j] for k in range(5))==P[i][j] for i in range(5) for j in range(5))
assert 2*sum(P[i][i] for i in range(5))+4==12
