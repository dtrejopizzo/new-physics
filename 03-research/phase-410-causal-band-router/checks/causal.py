from fractions import Fraction as F
from math import isqrt
pi=F(22,7)
def up(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
c=F(2,5)
N=100000
floor=F(4,5)
for n in [2,3,4,8,16]:
    L=3*pi*up(F(n*(2*n-1)))/(2*c)
    jitter=F(1,1000*n**3)
    for r in range(1,100):
        degree=r*(4*n-1)
        ripple=8*n*(pi**2/32)**r
        err=ripple+pi*n*jitter
        beta=2*err*up(F(n))*L
        if beta<=F(1,4):break
    assert beta<=F(1,4)
    risk=(L+1/c)**2*(c+2*err)/(N*floor*(1-beta)**2)
    print(n,'power',r,'sections',2*degree,'latency/T',F(degree,n),
          'jitter/T',jitter,'beta upper thousandths',-(-1000*beta//1),
          'risk upper millionths',-(-risk*10**6//1))
