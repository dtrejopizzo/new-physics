from fractions import Fraction as F
from math import comb
for f in (-1,2,3,4):
    assert len({j*f%257 for j in range(257)})==257
    assert all(2*k*f%257 for k in range(1,257))
e,w,z,g=F(9,10),F(1,6),F(99,100)**2,F(49,50)
u=1-e
p=w*(1+2*u**2+3*u**4)
a=p+w*e**4
b=w*(e**2+e**4)
S=12*b*b*(2-a-2*b)*e**4*(p+w)/(1+e**2)**2
N=(1-2*(1-b)**4+(1-2*b)**4)*2*e**2/(1+e**2)**2
D=2+12*u*u+16*u**4
P=16*w**3*e**8*D*4*w*(1-u*u)
from itertools import product
from math import isqrt
moves=[(0,0,0)]+[(s*x,s*y,s*c) for x,y,c in [(1,0,1),(0,1,1),(0,0,2)] for s in (1,-1)]
freq=set()
for seq in product(moves,repeat=4):
    x,y,c=map(sum,zip(*seq))
    if not c:freq.add((x,y))
assert len(freq)==11 and (2,0) in freq and (-2,2) in freq
eps=F(1,25000)
A=g*S*g*2*z*F(99,100)/(6*p+1)
B=g*N*g*z
assert min(A,B)/2-2*eps>F(1,40)
for s in (-1,1):
    keep={(x,y) for x,y in freq if x not in (-2,-1,0,2) and y!=-s}
    assert keep=={(1,s)}
    print('retained',sorted(keep))
aliases=sorted((x,y) for x,y in freq if (x-1)%3==(y+1)%3==0)
assert aliases==[(-2,2),(1,-1)]
print('contrast at double resonance',aliases)
# Units of 30 degrees, inclusive continuous interval bounds.
for a,b in [(2,3),(3,4)]:
    assert 2*a>=4 and 2*b<=8
    if a==2:
        assert 2*a-b>=1 and 3*b<=11
print('minimum coefficient floor',F(1,40))
print('grid',8*3,'filter l1 upper',2**9)
