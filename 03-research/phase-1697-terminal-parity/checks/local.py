from math import isqrt
from itertools import product
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def rot(k):
    a=(1,0)
    for _ in range(abs(k)):
        a=mul(a,(3,4 if k>0 else -4))
    return a
# X basis. Y bra scaled by 2 on X eigenvector x is 1-i*y*x.
for n,y,x,z in product(range(3),(-1,1),(-1,1),(-1,1)):
    p=(-1)**n
    late=mul(mul(rot(3*z*x),rot(2*z*p*x)),(1,-p*y*p*x))
    ideal=mul(rot((3+2*p)*z*x),(1,-y*x))
    assert late==tuple(a*5**(5-abs(3+2*p)) for a in ideal)
    a,b=rot(n)
    assert mul((a,b),(a,b))[0]==2*a*a-25**n
print('24 E amplitudes, both memory branches, double-angle checks OK')
def clock(base,r,ks):
    roots=[200]*r+[40*k for k in ks for _ in range(2)]
    lo=base*10**6+sum(isqrt(x*10**12) for x in roots)
    return lo,lo+len(roots)
l=clock(100,6,[4,3,2])
o=clock(100,6,[4,1])
e=clock(100,4,[5])
assert e[1]<o[0]
print('late, odd, even, crossover',l,o,e,(l[0]-o[1],l[1]-o[0]))
