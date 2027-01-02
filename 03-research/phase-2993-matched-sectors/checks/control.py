from itertools import product
from fractions import Fraction as Q
for a,b,c,d in product((-1,0,1),repeat=4):
    S=a*c+a*d+b*c-b*d
    m=(abs(a)+abs(b))*(abs(c)+abs(d))
    u=2*(abs(a)+abs(b)+abs(c)+abs(d))-m
    assert abs(S)<=m and 2*abs(S)<=u
for m,l,r in product(range(21),repeat=3):
    z=20-m-l-r
    if z<0: continue
    x=min(m,l+r)
    y=min(x,l)
    weights=[2*y,2*(x-y),m-x,l-y,r-x+y,z]
    assert min(weights)>=0 and sum(weights)==20
    assert 2*x+m-x==min(2*m,m+l+r)
    t=min(m,z)
    assert 2*t+(m-t)+(z-t)+l+r==20
    assert 2*t+m-t==min(2*m,m+z)
eta=Q(9,10)
m=eta**2
u=2*eta-m
assert m*Q(707,1000)-u/2>Q(77,1000)
assert m*Q(707,1000)-(m+(1-eta)**2)/2>Q(77,1000)
assert 2*100000*Q(38,1000)**2/3**2>32
print('81 local tables, 1771 activation tables, both margins > .077, tail exponent > 32')
