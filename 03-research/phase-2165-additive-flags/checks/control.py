from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
N=40000
e=F(98,100)
q=e*F(99,100)
R=F(15,100)
lo=F(47,100)
for p in (lo,F(1,2),1-lo):
    b=1-p
    k=1+p*(1-e*p)/(e*b*b)
    old=6*k*k/q**2
    new=2*(4*k-1)/q**2
    U=(1+R*R/3)*new
    A=2*R/(2*e*lo)
    # product remainder via fourth moments
    C=root(3)*2*(4/q**2+2*R)/(e*lo**2*200)
    upper=(root(U)+A+C)**2
    print(p,'old floor/new ceil thousandths',int(old*1000),int(new*1000)+1,
          'reduction ppm floor',int((1-new/old)*10**6),'finite upper thousandths',int(upper*1000)+1)
    assert new<old and upper<24
