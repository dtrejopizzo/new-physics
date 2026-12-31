from fractions import Fraction as Q
from itertools import product
# Eisenstein arithmetic in basis 1,w. Vectors below omit 1/sqrt(2).
def mul(z,t):
    a,b=z
    c,d=t
    return a*c-b*d,a*d+b*c-b*d
def conj(z):
    a,b=z
    return a-b,-b
def add(terms):
    return tuple(map(sum,zip(*terms)))
O,I=(0,0),(1,0)
rays=[]
for w in (I,(0,1),(-1,-1)):
    v=[O,I,mul((-1,0),w)]
    rays.extend(v[j:]+v[:j] for j in range(3))
for x,y in product(range(3),repeat=2):
    assert add(mul(v[x],conj(v[y])) for v in rays)==((6,0) if x==y else O)
for i,j in product(range(9),repeat=2):
    z=add(mul(conj(x),y) for x,y in zip(rays[i],rays[j]))
    assert mul(z,conj(z))==((4,0) if i==j else I)
assert min(k for k in range(10) if 3*k>=9-3)==2
count=0
for a in range(2,65):
    for m in range(2,a+1):
        assert Q(1,a)+Q(a-m,a*m)==Q(1,m)
        count+=1
print('9 frame entries; 81 overlaps; 2 vacancies;',count,'basis weights')
