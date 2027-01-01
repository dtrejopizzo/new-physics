from fractions import Fraction as F
from itertools import product
from math import factorial,prod
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(121))
def ceil(x):
    return -(-x.numerator//x.denominator)
n=4200
mu=16666*F(17,60)
v,V=F(89,100),F(91,100)
d=F(14,100)
eps=F(1,100)
s=d/(v-d)
assert F(2,5)-2*eps>2*s
assert 3*(F(19,100)+eps)**2<F(1,5)
assert 2*s*s/(1+F(98,100))<F(19,100)**2 and 1-s*s>F(98,100)**2
x=n*d*d
bad=18*tail((mu-n)**2/(2*mu))+3*(x/6)**3*tail((x-6)/2)
gap=v*v-2*v*d-d*d
assert gap>0
assert F(7,2)**2>(48+F(24,n))/4 and F(1,64)**2>=F(1,n)
risk=((V/64+F(7,2*n))/gap)**2+4*bad
print('exception ceiling in trillionths',ceil(bad*10**12))
print('mean squared chord risk ceiling ppm',ceil(risk*10**6))
for edges in [[],[(0,1)],[(0,1),(1,2)]]:
    signs=[r for r in product((-1,1),repeat=3) if prod(r)==1 and all(r[i]==r[j] for i,j in edges)]
    print(len(edges),'edges',len(signs),'residual assignments')
    assert len(signs)==2**(2-len(edges))
q=F(17,20)
for gamma in [F(3,5),F(7,15)]:
    print('asymptotic worst risk constant',3/(q*v*v*gamma))
