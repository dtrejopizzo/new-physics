from fractions import Fraction as Q
from math import comb
a,c=Q(3,4),Q(1,4)
def h(j):
    return Q(1,j*(j-1))
for n in range(4,22,2):
    v,l=[],[]
    for j in (n,n+2):
        v.append(h(j)*c**j)
        l.append(h(j+2)*comb(j+2,2)*a*a*c**j)
    d=v[0]*l[1]-v[1]*l[0]
    assert d==a*a/2*c**(2*n+2)*(h(n)-h(n+2))>0
    print(n,2*n+4,d)
