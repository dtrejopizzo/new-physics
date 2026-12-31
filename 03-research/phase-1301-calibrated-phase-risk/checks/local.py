from fractions import Fraction as F
from math import factorial,isqrt
def root(x):
    k=10**14
    return F(isqrt(x.numerator*k*k//x.denominator)+1,k)
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(90))
def match(s):
    if not s:
        yield ()
        return
    i=min(s)
    for j in s-{i}:
        for rest in match(s-{i,j}):
            yield ((i,j),)+rest
from itertools import combinations
M=list(match(set(range(6))))
assert len(M)==15
for x in combinations(range(6),3):
    assert sum(all((a in x)!=(b in x) for a,b in m) for m in M)==6
v=e=t=F(0)
for n,d,a in [(75000,F(285,10000),F(45,100)),(25000,F(95,1000),F(25,100))]:
    V=F(22,100)/(n*d*d)
    H=1+2/d
    v+=V
    e+=root(V*V+H*H*V/n**2)/(1-a)
    t+=tail(a*a/(2*(V+H*a/(3*n))))
u=(root(v)+e)**2+4*t
assert u<F(572,100000)
assert F(95393,100000)**2<F(91,100)
assert 1/(1+2500*(1-F(95393,100000)))>F(860,100000)
assert 3*u<2*F(860,100000)
assert F(99,100)**3-F(2,100)>F(95,100)
print('risk upper in millionths rounded up',1+u*1000000//1,'passive lower > 8600 millionths')
