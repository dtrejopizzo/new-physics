from fractions import Fraction as F
from itertools import combinations
from math import comb
L=512
s=[F(min(k,L-k)*2,L) for k in range(L)]
assert sum(s)==256 and 13**2<sum(x*x for x in s)<14**2
print("shift squared norm / pi^2",sum(x*x for x in s))
def coeff(m):
    return F(m*(m+1),12)+F((m+1)*(2*m+1),6*m)
for m in range(1,10):
    paths=[]
    for j in range(m+1):
        paths.append([tuple(sum(i<t for i in a) for t in range(1,m+1))
                      for a in combinations(range(m),j)])
    for j in range(m):
        avg=F(sum(sum((u-v)**2 for u,v in zip(a,b))
                  for a in paths[j] for b in paths[j+1]),comb(m,j)*comb(m,j+1))
        pred=F(j*(m-j)+(j+1)*(m-j-1),6*m)*(m+1)+F((m+1)*(2*m+1),6*m)
        assert avg==pred<=coeff(m)
assert all(coeff(i)<coeff(i+1) for i in range(1,500))
print("differential multiplier",coeff(500))
base=F(1441,10**6)-(F(22,7)/502)**2
R=F(164060204,10**12)
for c,r in [(100,6),(0,9)]:
    x=(500*c+coeff(500)*r)/10**10
    bound=base+2-(2-R)*(1-x)
    print(c,r,"in 1e-10 units, sufficient risk bound rounded up / 1e12",bound*10**12//1+1)
    assert bound<F(1604,10**6)
