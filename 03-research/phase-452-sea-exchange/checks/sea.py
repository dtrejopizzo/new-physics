from fractions import Fraction as F
from math import isqrt
p=F(314,100)
beta=F(2,9)
L=3600
B=26
tail=1/(4*p**2*beta**3*L**3*(1-1/(16*beta**2*L**2))**2)
E=2*tail*(1+F(L,1260))
assert E<1
rank=6*49995
tau=B*E/(1-E)
assert 2*tau<F(2,10**8)
def up(x):
    return -(-x*10**12//1)
print('total occupancy and post-read holes in trillionths',up(tau),up(2*tau))
print('register modes per side',rank)
energy=F(323,100)*(2*F(isqrt((rank*tau).numerator*10**18//(rank*tau).denominator)+1,10**9)+tau)
print('post-read excess energy in millionths',-(-energy*10**6//1))
# scalar eigenchannel identities, signal occupation between zero and one
for i in range(101):
    a=F(i,100)
    for s in (F(0),F(1,2),F(1)):
        holes=2*a-a*a-a*s
        particles=a-a*a+s-a*s
        assert particles-holes==s-a
        assert a*(1-a)<=holes<=2*a
print('303 spectral fixtures passed')
