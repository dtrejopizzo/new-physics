from fractions import Fraction as F
from itertools import product
from math import prod
a=F(2,5)
L=F('.398')
assert a*a*F('.992')>L*L
n=8
V=(4*(n-2)*a*(1-a)+2*(1-L*L))/(n*(n-1))
print(25*V)
t0=F('.399198')
assert (t0-F('.000802'))**2<=a*a*F('.992')
ratio=25/(F(100000)/V+1/F('.000802')**2)/F('.004')**2
assert t0+F('.000802')==a and ratio<F('.678')<F(56499,81499)
print('risk fraction',ratio)
for tau in [F(63,100),F(3,5)]:
    t=tau*tau
    for law in [list(product((-1,1),repeat=4)),[(-1,)*4,(1,)*4]]:
        d={}
        for s in product((-1,1),repeat=8):
            w=prod((1+tau*x)/2 for x in s)/len(law)
            for z in law:
                y=tuple(z[i]*(s[2*i]+s[2*i+1])//2 for i in range(4))
                d[y]=d.get(y,0)+w
        assert sum(d.values())==1
        assert all(sum(y[i]*w for y,w in d.items())==0 for i in range(4))
        assert sum(y[0]*y[1]*w for y,w in d.items())==(t if len(law)==2 else 0)
        if len(law)==2:
            est=lambda y:F(4*sum(y)**2-8,56)
            assert sum(w*est(y) for y,w in d.items())==t
            assert sum(w*(est(y)-t)**2 for y,w in d.items())==(24*t*(1-t)+2*(1-t*t))/56
print('zero means, cross moments, folded variance passed')
