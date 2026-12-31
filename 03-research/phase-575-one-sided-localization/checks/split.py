from fractions import Fraction as F
from math import factorial
K=50000
R=2*10**20
T=11*10**15
D=10**13
n=64
r=F(n,4*10**19)
a=F(4,10**7)
M=64/a
assert (T+D)*(F(2*K,32)*r+r*r/64)+2*r<64
assert (1+2*M*r)**64<2
assert 2*K<400**2 and T<(11*10**7)**2
lo=(2+M+11*10**7+2*a*(T+D)/32)/R
hi=F(400*11*10**7*4*2*3**64*factorial(n),1)/(r*R)**n
pulse=232*F(22,7)
amp=pulse*(lo+hi)
# smooth time and space commutator bounds
ct=F(10,10**15)*F(64*32,K*K)
cs=pulse*F(10,R)*F(64,K)
assert F(132*2,K)+F(132*4,3*K)<F(12,1000)
cost=2*amp+2*ct+4*cs
print('amplitude trillionths',int(amp*10**12)+1)
print('event trillionths',int(cost*10**12)+1)
assert cost<F(9,10**9)
print('radius factor',5*10**26//R)
