"""Exact endpoint arithmetic. The monotonicity argument is analytic."""
from fractions import Fraction as F
alpha=F(43,25)
def bound(a,k):
    w=lambda x:x/(alpha*(1-x)+k*x)
    u=(w(a)+w(1-a))/2
    s=a*(1-a)
    assert u==(alpha+2*(k-alpha)*s)/(2*(alpha*k+(k-alpha)**2*s))
    return (1-k*u)/(1-(k-2)*u)
def price(a):
    r=a/(1-a)
    d,v,c=F(68,25)+r,F(113,75)+r,F(2,5)
    det=d*v-c*c
    assert det>0
    return 5-r*(v+4*d-4*c)/det
assert price(F(1,2))>2
for i in (17,18,19):
    a=F(i,100)
    k=price(a)
    new=bound(a,k)
    assert (new<F(5,9))==(i>=18)
    assert bound(a,5)>F(5,9)
    if i==18:
        assert bound(a,5/(1+a/(1-a)/F(71,25)))>F(5,9)
    print(a,"price",k,"joint",new,"C only",bound(a,5))
