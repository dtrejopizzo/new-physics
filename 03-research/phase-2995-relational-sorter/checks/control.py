from fractions import Fraction as Q
from itertools import product
# Input order S0,S1,R0,R1. Output order D0,D1,F0,F1.
for i,j in product(range(2),repeat=2):
    a,b=[0,2][i],[1,3][j]
    assert (int(a>=2)+int(b>=2)==1)==(i!=j)
    if i!=j:
        assert min(a,b)==i and max(a,b)==3-i
        assert (a>b)==bool(i)
eta=Q(97,100)
u=eta**2/2+eta*(1-eta)
assert u==eta*(2-eta)/2
v=(eta/(2-eta))**2*Q(9802,10000)
t=Q(21,100)
assert 2*Q(12,100)**2<(v*(t-t**3/6))**2
h=Q(99,100)*v*(1-t*t/2)*Q(707,1000)
assert h>Q(595,1000)
assert 4*1600+5500==11900
assert 2*50000*(u*u-Q(11900,50000))**2>12
assert 1600*Q(11,100)**2/2>9
assert 5500*Q(48,1000)**2/2>6
assert 5500*Q(47,1000)**2/2>6
print('4 rail paths, one-station herald',u,'visibility floor',v)
print('11900 required, score > .595, shortage exponent >12, training >9, test tails >6')
