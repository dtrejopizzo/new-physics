from fractions import Fraction as F
from itertools import product
count=0
for m,a,r in product([F(i,12) for i in range(7,12)],[F(i,10) for i in range(1,10)],[F(i,100) for i in range(1,10)]):
    n=1-m
    b=m+(1-2*m)*a
    w=m*(1-a)+n*(a+r)
    assert w==b+n*r
    assert m*(1-a)*n*(a+r)>=m*n*r
    assert 4*m*n*r/w==4*m*n*(r/b)/(1+n*r/b)
    assert 1/n-1/m==(m-n)/(m*n)
    count+=1
print(count,'single-mode identities')
for xs in product([F(i,8) for i in range(9)], repeat=3):
    m=sum(xs)/3
    if m<=F(1,2) or m==1: continue
    n=1-m
    core=[x for x in xs if abs(x-m)<=n**2]
    tail=[x for x in xs if x not in core]
    d=lambda x,y:x+y-2*x*y
    assert all(d(x,y)>=abs(x-y) for x,y in product(xs,repeat=2))
    assert all(d(x,y)>=(1-n)*d(x,m) for x in xs for y in core)
    assert sum((x-y)**2 for x in core for y in core)<=2*len(core)*sum((x-m)**2 for x in core)
    v=sum((x-m)**2 for x in xs)/3
    for x in tail:
        assert sum((x-y)**2 for y in core)/3 <= (x-m)**2*(1+v/n**4)
print('three-atom spectral checks passed')
