from fractions import Fraction as F
from itertools import product
def transpose(a):
    return list(zip(*a))
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in transpose(b)] for row in a]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
f=[F(3,5),F(4,5)]
energies=[1,3]
count=0
for t,i,j in product([F(1,20),F(1,10),F(1,8)],range(5,11),range(5,11)):
    s=2*t/(1+t*t)
    c=(1-t*t)/(1+t*t)
    d=1-c
    V=[F(i,10),F(j,10)]
    v=dot(V,[x*x for x in f])
    U=[[c]+[-s*x for x in f]]+[[s*x]+[int(k==l)-d*x*y for l,y in enumerate(f)] for k,x in enumerate(f)]
    assert mul(U,transpose(U))==[[1,0,0],[0,1,0],[0,0,1]]
    W=mul(mul(U,[[0,0,0],[0,V[0],0],[0,0,V[1]]]),transpose(U))
    assert W[0][0]==s*s*v
    for k in range(2):
        assert W[k+1][0]==-s*f[k]*(V[k]-d*v)
    energy=dot(energies,[V[k]-W[k+1][k+1] for k in range(2)])
    weights=[x*x*y for x,y in zip(f,energies)]
    assert energy==2*d*dot(weights,V)-d*d*v*sum(weights)
    assert sum(V[k]-W[k+1][k+1] for k in range(2))==s*s*v
    count+=1
print(count,'exact exchange, coherence, charge and energy checks')
