from fractions import Fraction as F
from math import comb, prod
for m in (2,3,5,8):
    n,k=4*m,2*m+1
    nodes=[F(i,8*m) for i in range(-2*m,2*m+1) if i]
    beta=F(1,16*n)
    def P(x):
        return (1-x*x)**(m-1)*sum((-1)**j*comb(k,2*j+1)*x**(2*j)*(1-x*x)**(m-j) for j in range(m+1))/k
    a=[2*P(-1/u)/(beta*(1+u)*prod(1-v/u for v in nodes if v!=u)) for u in nodes]
    for j in range(n+1):
        x=F(2*j-n,n)
        ds=[(1+x*u)/(1+u) for u in nodes]
        v=beta*(1-x)/2
        h=1-v*v*sum(1/d for d in ds)
        R=v*sum(b/d for b,d in zip(a,ds))
        assert F(1,2)<=h<=1 and R*prod(1+x*u for u in nodes)==(1-x)*P(x)
        if x==0:
            assert R==1
            print(m,'nodes',n,'L/eta',2/h)
