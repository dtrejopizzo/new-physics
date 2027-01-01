from fractions import Fraction as F
from itertools import product
def sign(p,x):
    return 1 if not p or not x or p==x else -1
for i,j in product(range(4),repeat=2):
    assert sum(sign(p,2)*sign(q,1)*sign(p,i)*sign(q,j)
               for p,q in product(range(4),repeat=2))==16*((i,j)==(2,1))
for n in range(101):
    z=F(n,400)
    t=F(1,8)
    u=t*(1+z)
    c=F(3,4)
    cp2=c*c*t*t*(1+u*u)/(u*u*(1+t*t))
    assert F(9,25)<=cp2<=c*c
    assert cp2*u*u/(1+u*u)==c*c*t*t/(1+t*t)
    assert cp2*(1+z)**2/(1+u*u)==c*c/(1+t*t)
    k=F(n,100)
    power=max(0,1-2*k)
    assert (power>0)==(k<F(1,2))
    assert 3*power/5-power==-2*power/5
print('16 detector coefficients, 101 collision pairs and 101 storage powers pass')
