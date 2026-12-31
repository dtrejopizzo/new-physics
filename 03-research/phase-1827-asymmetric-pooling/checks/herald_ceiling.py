from fractions import Fraction as F
from math import factorial
eta=F(4,5)
c=eta**2/(36*121)
assert 10*c<F(1,500)
assert F(499,500)/2*36*121/(eta*F(101,100))>2600
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(16))
assert exp_lower(F(7,3))>10 and 1103*F(7,3)<2600
# exp(2.3)<10 via a geometric tail
x=F(23,10)
assert exp_lower(x)+x**16/factorial(16)/(1-x/17)<10
assert 2*F(22,7)*(F(1600,4)+F(1,2))+1<1100*x
e=F(199,1000)
assert 1-eta-(1/eta-1)*c/(1-eta)**2>e
angle=F(6,7)*F(22,7)
s=F(43,100)
assert F(314,700)-F(314,700)**3/6>s
K=(1+angle/s)/(F(628,100)*(12-1/s))
C=K**2
maxpoint=(F(6,7)*(1+e)*C/e)**7
weight=2*e*maxpoint/6
assert weight<F(8,10**10)
assert 50000*weight<F(4,10**5)
assert 25000*weight<F(2,10**5)
assert 50000*2*10**1094<10**1100
print('profitable Bell-triplet: first occupation < 10^-1100')
print('first RMS angular frequency times duration > 1600')
print('charge-preserving fixed-row separable-relative trace gain < 8/10^10')
print('50000 independent blocks: charge-only entangled mixture budget < 4/10^5')
assert 8*weight<F(64,10**10)
print('arbitrary local parity readout: relative trace gain < 64/10^10')
