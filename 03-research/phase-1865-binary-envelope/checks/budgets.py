"""Exact algebraic regression tests, with no floating point optimization."""
from fractions import Fraction as F
count=0
for i in range(1,10):
    r=F(i,10)
    a,c=(1+r)/2,(1-r)/2
    M,h=1+r*r,2*r
    for j in range(1,10):
        T=M+(2-M)*F(j,10)
        k=T/(T+h)
        z=k*(1+r)
        d=z-a
        p,q=a*d,c*c
        rho=(q-d*d)*a/(r*d)
        assert 0<rho<1 and p>q
        assert (q-p*rho)/(p-q*rho)==d/a
        assert 2*(p-q)==(1-k)*(T-M)
        assert z*z+k*k*(T-M)==k*T
        u=c*(a*p-d*q)/(p*p-q*q)
        v=c*(a*q-d*p)/(p*p-q*q)
        assert u>0 and v>0 and u+v>1 and v/u==rho
        count+=1
    assert F(2,1)/(2+h)*(1+r)==1
assert F(6*4,6+4)==F(12,5)
print('interior triples',count,'thresholds',9,'benchmark',F(12,5))
