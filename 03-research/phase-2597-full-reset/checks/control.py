from fractions import Fraction as F
from math import comb
for a in [F(1,10),F(1,2),F(4,5)]:
    t=(1+a*a)/2
    r=a*a/t
    assert 2*t-1==t*r==a*a
    print(a,r,(1-r)/(1+r))
for k in range(101):
    l=F(k,100)
    h=sum(comb(6,j)*l**j*(1-l)**(6-j) for j in range(3,7))
    assert h<=20*l**3
print('101 triple checks')
