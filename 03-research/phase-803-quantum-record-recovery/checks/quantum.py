from fractions import Fraction as F
from math import comb
for L in (4,8,16,24,32):
    n=next(n for n in range(1,100) if 6*L*F(1,3**(2*n))<=F(1,2**L))
    assert sum((F(1,2)+F(2)**(-j-1)) * F(2)**j for j in range(-L,0)) < (L+1)/2
    d=F(1,2**L)
    m=[F(1,4),d,F(3,4)-d]
    r=[d*d,d,1-d-d*d]
    assert sum(r)==sum(m)==1 and all(0<x<2*y for x,y in zip(r,m))
    w=sum(r[:2])/sum(m[:2])
    assert 2*abs(r[1]-w*m[1])<=2*d
    assert w<=5*d
    print(L,n,2*L*n,4*d)
# Gauss two-node rule on [1,2] via squared offset
for k in range(4):
    assert sum(comb(k,i)*F(3,2)**(k-i)*F(1,12)**(i//2)
               for i in range(0,k+1,2))==F(2**(k+1)-1,k+1)
