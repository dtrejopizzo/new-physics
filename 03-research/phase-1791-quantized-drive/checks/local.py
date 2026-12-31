from fractions import Fraction as F
from math import factorial
def exp_lo(x):
    return sum(x**i/factorial(i) for i in range(32))
N,k=100000,250
b2=F(1,1000)
eta=F(1,10000)
n=F(22,7)**2/(4*b2)
assert n<2470
D=1-2*F(31,10000)
v2=(1-eta*b2)*(1-(1-D**2)/(1-eta*n))
assert v2>F(9917,10000)**2
x=F((310-k)**2,620)
assert exp_lo(x)>100
mean=N*(1-F(999,1000)*F(1999,2000)*(1-b2/2-F(1,1000)))/2
assert mean<=150
# multiplicative upper tail at 251
assert exp_lo((251-mean)**2/(251+mean))>10000
maxb2=2*(1/F(999,1000)-1)
minn=F(314,100)**2/(4*maxb2)
assert minn>1200 and exp_lo(F(12))>100000
assert F(N,2*100000*251)<F(1,500)
print('photons upper',2470,'visibility lower',F(9917,10000))
print('honest expected errors upper',mean,'unshielded pass lower',F(499,500))
