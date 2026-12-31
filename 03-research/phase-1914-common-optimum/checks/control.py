from fractions import Fraction as F
from math import comb, prod
for m in (2,3,5,8):
    n,k=4*m,2*m+1
    nodes=[F(i,8*m) for i in range(-2*m,2*m+1) if i]
    beta=F(1,16*n)
    def P(x):
        return (1-x*x)**(m-1)*sum((-1)**j*comb(k,2*j+1)*x**(2*j)*(1-x*x)**(m-j) for j in range(m+1))/k
    a=[2*P(-1/u)/(beta*(1+u)*prod(1-v/u for v in nodes if v!=u)) for u in nodes]
    def ratio(ds,b):
        tail=-b*sum(t/d for t,d in zip(a,ds))/(2-b*b*sum(1/d for d in ds))
        v=[(t-b*tail)/d for t,d in zip(a,ds)]
        assert 2*tail+b*sum(v)==0
        return sum(t*w for t,w in zip(a,v))**2/(sum(t*t for t in a)*(sum(w*w for w in v)+tail**2))
    ds=[2/(1+u) for u in nodes]
    full=ratio(ds,beta)
    visible=ratio(ds,F(0))
    assert full==ratio(ds,-beta) and 0<full<1 and 0<visible<1
    assert ratio([F(2)]*n,F(0))==1
    print(m,'floor squared ratios times 10^9',int(full*10**9),int(visible*10**9))
