from fractions import Fraction as F
from itertools import product

def check(p):
    n=len(p)
    rows=[]
    for x in product((0,1),repeat=n):
        w=F(1)
        for i,t in enumerate(x):
            w*=p[i] if t else 1-p[i]
        rows.append((x,w))
    assert sum(w for x,w in rows)==1
    v=[t*(1-t) for t in p]
    def mean(k,i):
        r=[(x,w) for x,w in rows if sum(x)==k]
        return sum(x[i]*w for x,w in r)/sum(w for x,w in r)
    mu=[[mean(k,i) for i in range(n)] for k in range(n+1)]
    K=sum(p)
    equal=True
    for i,j in product(range(n),repeat=2):
        S=4*((i==j)*v[i]-v[i]*v[j]/sum(v))
        def residual(x,h):
            return mu[sum(x)][h]-p[h]-v[h]*(sum(x)-K)/sum(v)
        gap=4*sum(w*residual(x,i)*residual(x,j) for x,w in rows)
        I=4*sum(w*(x[i]-mu[sum(x)][i])*(x[j]-mu[sum(x)][j]) for x,w in rows)
        assert S-I==gap
        equal &= I==S
        if n==2 and i==j:
            a,b=p
            assert I/S==1-(a-b)**2/(a+b-2*a*b)
    assert equal==(len(set(p))==1)
for n in range(1,5):
    for p in product((F(1,10),F(1,2),F(9,10)),repeat=n):
        check(p)
print('120 product laws, conditional covariance, equality and two-packet ratios OK')
print('opposed .1 and .9 ratio',1-F(64,82))
