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
eta=F('.992')
h=(1+eta)/2
delta=F('.00046')
assert delta**2>(1-(eta*L)**2)*m/(n*(N-1))
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
for r,row in enumerate(rows):
    C=sum(v for v,y in zip(row,W) if sum(y)==2)
    P=(C+F(2,25))/6
    b=F(4,25)*(F(1,4)+F(r,4)+F(r*(r-1),12))
    t=m*b
    assert t>350
    v=(1-L**2)*(1/t+3/t**2)
    risk=(F(4,10**6)+(1250*P+625*(1-eta))/n+(up(v)*20/19+delta+1-h)**2)/(h*L)**2
    print(r,P,b,'risk upper in billionths',-(-risk//F(1,10**9)))
    assert risk<F('.00194')
assert 2**350>10**90
assert F('1.08')**20<5
assert (1-F(1,25)*(1-F('1.032')/F('1.08')))**m < F(1,10**6)
assert F('.916')-2*F('.008')==L
