from fractions import Fraction as F
from math import factorial
def lower(x):
    y=F(11,7)*x
    return max(0,sum((-1)**k*y**(2*k)/factorial(2*k+1) for k in range(6)))
n=512
total=F(0)
for i in range(3*n):
    a,b=F(i,n),F(i+1,n)
    total+=2*a/(1+b)**2*lower(max(abs(a-1),abs(b-1)))**2/n
print('amplitude lower in millionths',int(total*10**6))
assert total>F(74,100)
for i in range(1,21):
    for j in range(1,21):
        t,r=F(i,20),F(j,20)
        vac=(1-t)/3+((1-t)**2+(1-r)**2)/6+(1-t)*(1-r)**2/3
        split=t*r*(1-r)/6
        assert 2*t*r/6-4*split==t*r*(2*r-1)/3
        assert (split>=t*r/12)==(r<=F(1,2))
        assert 0<=vac<=1
t,r=F(14,15),F(9,10)
gap=t*r*(2*r-1)/3-(1-t)/3-((1-t)**2+(1-r)**2)/6-(1-t)*(1-r)**2/3
print('400 tests; extended gap',gap)
assert gap>F(19,100)
