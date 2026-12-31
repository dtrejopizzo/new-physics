from math import factorial
from fractions import Fraction as F
K=2*10**11
R=5*10**26
T=10**16
D=10**13
n=64
r=F(64,14*10**25)
assert F(16,81)*F(132,64)*F(132*128,3)<60**2
assert (D+T)*(F(2*K,32)*r+r*r/64)+2*r<64
assert (1+2*128000*r)**64<2
assert 2*K<10**12
high=F(10**6*10**8*4*2*3**64*factorial(n),1)/(r*R)**n
low=F(2+128000+10**8,1)+F(2,32000)*(T+D)
assert high<F(1,10**14)
assert low/R<F(2,10**15)
# high square, adjacent cross, separated cross for each of two devices
cost=2*F(132+2*198+2*60,K)+2*232*F(22,7)*(high+low/R)
assert cost<F(9,10**9)
print('event upper trillionths',int(cost*10**12)+1)
print('radius reduction factor',10**40//R)
