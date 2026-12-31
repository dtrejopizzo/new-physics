from fractions import Fraction as F
from itertools import product
s=F(2,5)
assert 3*s*s/(1-s)==F(4,5)
assert (1+3*s)/4-F(1,2)==F(1,20)
L,U=434258,434259
assert 3*L*L+L*10**6<10**12<3*U*U+U*10**6
print('threshold outward millionths',L,U)
V=[(1,0,0,-1),(0,1,0,-1),(0,0,1,-1)]
for x,y in product(V,repeat=2):
    assert sum((x[0]+x[i])*(y[0]+y[i]) for i in range(1,4))==sum(a*b for a,b in zip(x,y))
for d in [F(1,10),F(1,100),F(1,10000)]:
    p=[d,d,F(1,2)-d,F(1,2)-d]
    b=[1,-1,0,0]
    pair=sum(F((b[0]+b[i])**2,3)/((p[0]+p[i])*(1-p[0]-p[i])) for i in range(1,4))
    noisy=sum(s*s*y*y/(s*x+(1-s)/4) for x,y in zip(p,b))
    assert noisy/pair==3*s*s/(1-s+4*s*d)
    print('interior mass',d,'ratio',noisy/pair)
assert (s+(1-s)/4)==F(11,20)
print('uniform guessing: pair 1/2, noisy 11/20')

