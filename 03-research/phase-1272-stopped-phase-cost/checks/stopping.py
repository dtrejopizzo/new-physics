from fractions import Fraction as F
from math import comb
def H(n,i,j,k):
    if not 0<=k<=i or not 0<=j-k<=n-i:
        return F(0)
    return F(comb(i,k)*comb(n-i,j-k),comb(n,j))
cases=0
for n in range(2,19):
    left=[F(1)]
    mass=[F(0)]*(n+1)
    for i in range(n):
        stop=[v*(F(k+1,i+2) if i<n-1 else 1) for k,v in enumerate(left)]
        for j in range(n+1):
            law=[H(n,i,j,k) for k in range(i+1)]
            mass[j]+=sum(a*b for a,b in zip(stop,law))
            assert sum(v*(k-F(i*j,n))**2 for k,v in enumerate(law))==F(i*(n-i)*j*(n-j),n*n*(n-1))
            if j:
                for k,v in enumerate(law):
                    assert v*(j-k)/j+H(n,i,j,k+1)*(k+1)/j==H(n,i,j-1,k)
                    cases+=1
        u=[a-b for a,b in zip(left,stop)]+[F(0)]
        left=[(u[k]*(i+1-k)+u[k-1]*k)/(i+1) for k in range(i+2)]
    assert all(x==1 for x in mass)
print(cases,"deletion identities, stopping normalization and bridge variance passed")
