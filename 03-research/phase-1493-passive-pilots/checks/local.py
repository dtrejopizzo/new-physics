from fractions import Fraction as F
from itertools import product
from math import comb,prod
W=list(product(range(2),repeat=4))
R=range(5)
a=F(2,5)
def P(x,y):
    return prod(a*(s+i) if j else 1-a*(s+i)
                for s,i,j in zip((1,1,0,0),x,y))
rows=[[sum(P(x,y) for x in W if sum(x)==r)/comb(4,r) for y in W] for r in R]
from math import isqrt
N=100000
m=9000
n=N-m
L=F('.9')
eta=F('.996')
h=(1+eta**2)/2
delta=F('.00044')
assert delta**2>(1-L**2)*m/(n*(N-1))
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
for r,row in enumerate(rows):
    C=sum(v for v,y in zip(row,W) if sum(y)==2)
    P=(C+F(2,25))/6
    b=F(4,25)*(F(1,4)+F(r,4)+F(r*(r-1),12))
    t=m*b*eta**2
    assert t>350
    v=(1-L**2)*(1/t+3/t**2)
    risk=F(1,10**90)+((1250*P+1250*(1-eta))/n+(up(v)+delta+1-h)**2)/(h*L)**2
    print(r,P,b,'risk upper in billionths',-(-risk//F(1,10**9)))
    assert risk<F('.0019')
assert 2**350>10**90
