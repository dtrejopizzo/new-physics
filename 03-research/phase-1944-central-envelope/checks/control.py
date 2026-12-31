from fractions import Fraction as Q
from itertools import product
n=0
for i,j,k in product(range(13),repeat=3):
    g,b,t=Q(i,12),Q(j,12),Q(k,12)
    h=min(1,b/g) if g else 0
    assert h*g==min(g,b)
    if g and 0<b<1:
        assert (h==b)==(g==1)
    r=g*(1-t)
    children=(b*r,(1-b)*r)
    c=[x/(1-t) for x in children] if t<1 else [g,0]
    assert sum(c)==g
    assert all(x+y*t==y for x,y in zip(children,c))
    n+=1
for i in range(1,100):
    e=Q(i,100)
    integral=sum(min(Q(j,100),e)+min(Q(j+1,100),e) for j in range(100))/200
    assert integral==e-e*e/2>e/2
print(n,'central and reserved-tail tests; 99 exact piecewise-linear integrals')
