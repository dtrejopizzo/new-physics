from fractions import Fraction as F
from itertools import combinations,permutations
def det(m):
    return sum((-1)**sum(i>j for h,i in enumerate(p) for j in p[h+1:])*m[0][p[0]]*m[1][p[1]]*m[2][p[2]] for p in permutations(range(3)))
for k in range(6,66):
    t=F(1,k)
    C,S=(1-t*t)/(1+t*t),2*t/(1+t*t)
    c,s=[1],[0]
    for _ in range(8):
        x,y=c[-1],s[-1]
        c.append(x*C-y*S)
        s.append(x*S+y*C)
    m=[[s[j],s[2*j],j*c[j],j*c[2*j]] for j in (1,2,4)]
    assert s[8]-2*c[2]*s[4]!=0
    assert any(det([[row[l] for l in cols] for row in m]) for cols in combinations(range(4),3))
for k in range(2,52):
    for h in range(2,52):
        N=k**4
        eta=F(1,h)
        r=max(F(1,k),eta)
        assert 1/(r*r*N)<=F(1,k*k) and eta**2/r<=eta
print("60 rank and residual checks, 2500 pilot scales OK")
