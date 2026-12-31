"""Rational costs, Fourier cancellations and phase concentration constants."""
from fractions import Fraction as F
from math import gcd
T=F(3,10)
gap=F(4,15)/50
eta=F(4,5)
for L,rho in [(10,F(18,25)),(4,F(1))]:
    d=F(4,15)*F(16,25)/rho
    local=(eta+F(11,10)*T)**2
    u=local+10*d*T*(1-T)
    star=local+20*d*T*(1-T)
    price=10*L*L*u
    print("inverse",L,"zero overlap endpoint",gap/(gap+price))
    a=(gap/(2*eta))**2/price
    print("unrestricted sufficient endpoint",a/(1+a))
    eps=F(1,10**6) if L==10 else F(1,10**5)
    delta=eps/(1-eps)
    slack=gap-price*delta
    assert slack>0
    rate=slack**2/(20*delta*L*L*u*star)
    print("tail exponent per site at",eps,rate)
    assert rate>F(1,2000)
# P is the first six Fourier lines on 20 sites.
# A length-six geometric sum vanishes exactly for nontrivial sixth roots.
n=20
edges=[k for k in range(1,n) if 6*k%n]
assert 1 in edges and 10 not in edges and gcd(n,edges[0])==1
assert 1 in edges and 9 in edges
assert sum((-1)**i for i in range(n))==0
print("connected, opposite vertices at distance two, alternating phases sum to zero")
