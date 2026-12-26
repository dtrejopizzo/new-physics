"""Exact three-outcome separation by integer complex arithmetic."""
from itertools import combinations, permutations
from fractions import Fraction as F

def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c

def conj(x):
    return x[0],-x[1]

def total(xs):
    a=b=0
    for c,d in xs:
        a+=c
        b+=d
    return a,b

def det(A,S):
    def signed(p):
        x=((-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:]),0)
        for i,j in zip(S,p):
            x=mul(x,A[i][j])
        return x
    a,b=total(signed(p) for p in permutations(S))
    if b:
        raise ValueError("non-real determinant")
    return a

def test(t):
    I=range(5)
    G=[[(5*int(i==j),0) for j in I] for i in I]
    for i in range(1,5):
        G[0][i]=G[i][0]=(1,0)
    for i,h in ((1,1),(3,t)):
        G[i][i+1]=(0,h)
        G[i+1][i]=(0,-h)
    minors=[det(G,S) for k in range(6) for S in combinations(I,k)]
    if min(minors)<=0:
        raise ValueError("nonpositive Gram")
    # G here is five times the physical Gram. w is 99 times X* u.
    w=[(91,0),(10,-1),(10,1),(10,-t),(10,t)]
    for i in I:
        if total([mul((5,0),w[i])]+[mul(G[i][j],w[j]) for j in range(1,5)])!=mul((99,0),G[i][0]):
            raise ValueError("resolvent")
    n=99*w[0][0]-sum(a*a+b*b for a,b in w[1:])
    if n!=8605:
        raise ValueError("norm")
    H=[[total([mul((n,0),G[i][j]),mul((-5,0),mul(w[i],conj(w[j])))])
        for j in I] for i in I]
    return minors,F(det(H,(0,1,3)),(5*n)**3)

a,b=test(1)
c,d=test(-1)
if a!=c or b-d!=F(-4,215125):
    raise ValueError("separation")
print("Matching principal minors",len(a))
print("Projected minors",b,d)
print("Difference",b-d)
