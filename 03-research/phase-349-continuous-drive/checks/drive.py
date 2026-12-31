"""Rational beam, drive and inherited-state bounds."""
from fractions import Fraction as F
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
lo,hi=[4*sum(atan(F(1,j),n) for j in (2,3)) for n in (8,9)]
n=50000
S=F('.16')
P=F('.09')
tau=F('.06')
assert S/lo<P
# Integrated input derivative and receiver curvature, including initial terms.
dx=n*S*S+4*P*P/F('.04')
ddy=9*(dx+12*P*P)
res=ddy/(2*(3*lo/2)**4)
blind=n*S*S*9/(4*hi**2*(1+tau**2*hi**2)*(9+hi**2))
assert res<12<13<14<blind
assert n*P*P/2<=225
print('two-tap residual upper thousandths',1+int(1000*res))
print('one-tap blind lower thousandths',int(1000*blind))
print('total response energy upper',n*P*P/2)
