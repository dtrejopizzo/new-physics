# Basis a,b,s,w. L/i maps a to b/2 and s to b/sqrt(2).
# Use integer 2L/i for a and an independent unit coefficient for s.
# Twice the unnormalized count kernel is written in a,b,w.
from itertools import product
def hop(i,j,x):
    if not x>>j&1:
        return None,0
    sign=(-1)**bin(x%(1<<j)).count('1')
    x^=1<<j
    if x>>i&1:
        return None,0
    return x^(1<<i),sign*(-1)**bin(x%(1<<i)).count('1')
def apply(ops,x):
    r={}
    for i,j,a in ops:
        y,v=hop(i,j,x)
        if v:
            r[y]=r.get(y,0)+a*v
    return r
def elem(A,B,x,y):
    return sum(a*apply(A,z).get(y,0) for z,a in apply(B,x).items())
u=[(i,j,1) for i,j in product((0,1),repeat=2)]
terms=[u,[(0,3,1),(1,3,1)],[(3,0,1),(3,1,1)],[(3,3,1)]]
n=0
for k,A in enumerate(terms):
    for j in (0,2):
        B=[(1,j,1),(j,1,-1)]
        for x,y in product(range(0,16,4),repeat=2):
            def block(t):
                return elem(A,B,x+t,y+t)-elem(B,A,x+t,y+t)
            assert block(1)-block(0)==2*(k==0 and j==0 and x==y)
            n+=1
print(n,'local commutator differences, scaled diagonal 2, physical coefficient 1/2')
