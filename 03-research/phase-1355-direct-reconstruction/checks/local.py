from fractions import Fraction as F
from math import factorial
from itertools import product
edges=[(-1,1,0),(0,-1,1)]
def hits(w):
    return [(i,j) for i,j in product(range(3),repeat=2) if all((w[k]+(i==k)-(j==k))%5==0 for k in range(3))]
for i,j in product(range(2),repeat=2):
    a,b=edges[i],edges[j]
    assert hits(a)==[(i,i+1)]
    assert len(hits([x-y for x,y in zip(a,b)]))==(3 if i==j else 0)
    assert len(hits([x+y for x,y in zip(a,b)]))==(0 if i==j else 1)
tau=(2*F(22,7))**4/(3*1000**4)
assert F(998,1000)*(1-tau)*(1-F(4,100)**2/2)**2>F(99,100)
assert 3*tau*500<F(1,10**6)
assert sum(F(196,11)**j/factorial(j) for j in range(45))>52*10**6
eps=F(1,100000)
bias=F(3,2)*(F(1,10**6)+98*eps)
r=F(99,100)*F(95,100)/16
pilot=F(57,4)+2*49**2*eps
signal=F(57,8)*F(33,64)+2*49**2*eps
v=pilot/66000
assert v<F(148,10000)**2
risk=(signal/34000+(F(148,10000)+2*bias)**2)/r**2
print('risk ceiling ppm',risk*10**6//1+1)
assert risk<F(123,1000)
