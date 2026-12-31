from fractions import Fraction as F
from itertools import permutations
from math import factorial
def det(a):
    n=len(a)
    total=0
    for p in permutations(range(n)):
        v=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        for i,j in enumerate(p):v*=a[i][j]
        total+=v
    return total
def cof(a,i,j):
    return (-1)**(i+j)*det([[x for l,x in enumerate(row) if l!=j] for r,row in enumerate(a) if r!=i])
for n in range(2,7):
    a=[[F(1,3+i+j) for j in range(n)] for i in range(n)]
    d=[F(1,2**(3*i)) for i in range(n)]
    b=[[x*d[i]/d[j] for j,x in enumerate(row)] for i,row in enumerate(a)]
    for i in range(n):
        for j in range(n):
            assert cof(a,i,j)==cof(b,i,j)*d[i]/d[j]
    print('cofactor identities',n,n*n)
# Example kappa=1, width <=1, C=4 exp(1) < 12.
# separated centers >=200, maximum six rows, N=10^5.
upper=F(10**5*3**6*6**2*12**5,2**100)
assert upper<F(1,10**10)
print('sum bound for separated cofactors only < 1e-10')
