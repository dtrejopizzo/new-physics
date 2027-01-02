from fractions import Fraction as F
from itertools import product
for n in range(1,7):
    def A(i,p,a):
        return complex((i+2*p+a)%5-2,(i*a+p)%3-1)
    def v(i,b):
        return complex(i-b,i+b)
    def y(j,a):
        return complex(a+1,j-a)
    r=range(n)
    lhs=sum(y(j,a).conjugate()*A(i,p,a).conjugate()*A(j,p,b)*v(i,b)
            for i,j,p,a,b in product(r,repeat=5))
    rhs=sum(sum(A(i,p,a).conjugate()*v(i,b) for i in r)*
            sum(A(j,p,b)*y(j,a).conjugate() for j in r)
            for p,a,b in product(r,repeat=3))
    assert lhs==rhs and abs(lhs)<2**40
for k in [2**i for i in range(1,12)]:
    d=32*k
    assert F(k,2*d)*(d//(2*k))+F(2*(d-1),3*d)<1
for i in range(1,200):
    s=F(i,400)
    assert (2*s+2>4*s+F(3,2))==(i<100)
print('6 Gaussian-integer identities, 11 physical budgets, 199 crossovers passed')
