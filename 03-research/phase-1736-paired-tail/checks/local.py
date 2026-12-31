from itertools import combinations,product
from fractions import Fraction as F
def det(A):
    if not A:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]) if x)
from math import comb
n=4
g=n//2
def entry(i,j):
    a,r=divmod(i,g)
    return (-1)**(r*(j//4))*(int(j%2==a) if a<2 else (-1)**((a-2)*(j%2)+(j//2)%2))
def dist(R):
    den=(2*g)**len(R)*2**sum(i>=2*g for i in R)
    for J in combinations(range(2*n),len(R)):
        yield J,F(det([[entry(i,j) for j in J] for i in R])**2,den)
law={}
for R in combinations(range(2*n),n):
    for J,p in dist(R):
        if len(set(j//2 for j in J))==n:
            a,b=law.get(R,(0,0))
            law[R]=a+p/2**n,b+p*sum((-1)**j for j in J)/2**n
for k in range(2*n+1):
    l=k//2
    total=F(0)
    for R in combinations(range(2*n),k):
        a=b=q=F(0)
        for J,p in dist(R):
            odd=[j for j in J if j^1 not in J]
            if len(odd)==k%2:
                q+=p
                if odd:b+=(-1)**(l+odd[0])*p
                else:a+=(-1)**l*p
        assert q<=(k if k%2 else 1)*F(k,2*n)**l
        total+=q
        for j,c in enumerate((a,b)):
            assert c==sum((-1)**sum(i not in T for i in R)*v[j] for T,v in law.items())
    assert total==comb(n,l)*(2*(n-l) if k%2 else 1)
    print('degree',k,'mass',total)
assert F(11,4)*F(3,5)**2<1
assert F(27,10)*F(94,106)**2>1
