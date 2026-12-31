from fractions import Fraction as F
from itertools import product
from math import prod
a=F(2,5)
g=F('.992')
l=F('.398')
assert l*l<a*a*g
J=(28*a+4*a**3)**2/(16*(1+14*l*l+l**4))+7*a*a+8*a**6/(1-a**4)
assert J<4
N=100000
I=a*a/(g*(1-a*a*g))
lower=1-N*(1-g)**2*I/4
R=F('.004')**2
n=4*N
V=(4*(n-2)*a*a*(1-a*a)+2)/(n*(n-1)*a**4)
assert lower>F('.69')>F('.653') and V/(R+V)<F('.767')
print('cat upper',J,'relative risk bounds',lower,V/(R+V))
assert (1-a*a)/(a*a)==F(21,4)
for z in (F(1),F('.996')):
    for b in product((0,1),repeat=4):
        for y in product((0,1),repeat=4):
            p=sum(prod(a*z*(s+t) if s==u else 1-a*z*(s+t)
                       for s,t,u in zip(w,b,y)) for w in product((0,1),repeat=4))/16
            assert p==prod((1+(2*u-1)*a*z)/2 for u in y)
print('mask enumeration passed')
