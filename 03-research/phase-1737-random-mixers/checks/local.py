from math import comb, prod
from itertools import product
from fractions import Fraction as F
def multiply(a,b):
    out={}
    for x,v in a.items():
        for y,w in b.items():
            z=tuple(i+j for i,j in zip(x,y))
            out[z]=out.get(z,0)+v*w
    return out
bits=list(product(range(2),repeat=4))
P={x:F(1 if sum(x)!=2 else F(1,2) if x[0]==x[1] else F(1,4)) for x in bits if sum(x)%2==0}
Q={x:1 for x in bits if sum(x)%2}
A={bits[0]:1}
for g in range(1,6):
    B=multiply(A,Q)
    A=multiply(A,P)
    totals=[0]*(4*g+1)
    for c in product(range(g+1),repeat=4):
        k=sum(c)
        mass=A.get(c,0)+g*B.get(c,0)
        totals[k]+=mass
        assert mass**2<=prod(comb(g,i) for i in c)*(64*g*k if k%2 else 1)
    for k,b in enumerate(totals):
        j=k//2
        assert b==comb(2*g,j)*(2*(2*g-j) if k%2 else 1)
    print(g,(g+1)**4,'sectors OK')
t=F(94,100)
assert t/(1-t/4)==F(188,153)<t+t*t/3
print('typical limit, identity',t/(1-t/4),t+t*t/3)
