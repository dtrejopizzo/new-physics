"""Unprojected two-derivative row Gram. First four bits are the donor."""
from fractions import Fraction as F
from itertools import combinations, product
def w(x):
    return F(1 if x==0 else 2 if x in (1,2,4,8) else 8 if x in (3,12) else 0,25)
def weight(x):
    return w(x&15)*w((x>>4)&15)*w(x>>8)
def act(x,i,create):
    if (x>>i)&1==create: return x,0
    return x^(1<<i),(-1)**bin(x% (1<<i)).count("1")
def row(pair,i,j):
    D={}
    # a_j a_i T - a_j T a_i + a_i T a_j - T a_i a_j
    for b,c in product((0,1,2,4,8,3,12),repeat=2):
        z=(b<<4)+(c<<8)
        for left,right,sign in [((j,i),(),1),((j,),(i,),-1),((i,),(j,),1),((),(j,i),-1)]:
            x,y=z+pair,z
            for k in left:
                y,t=act(y,k,1)
                sign*=t
            for k in right:
                x,t=act(x,k,0)
                sign*=t
            if sign: D[x,y]=D.get((x,y),0)+sign*w(pair)*w(b)*w(c)
    return D
def gram(a,b):
    return sum(v*b.get((x,y),0)/weight(x) for (x,y),v in a.items())/w(3)
owners={}
for pair in (3,12):
    for i,j in combinations(range(12),2):
        D=row(pair,i,j)
        n=sum(bool(pair&(1<<k)) for k in (i,j))
        if j<4: expected=1+4*n+8*(n==2)
        elif i<4: expected=(1+4*n)*F(71,25)
        elif i//4!=j//4: expected=F(71,25)**2
        else: expected=F(181,25) if i//2==j//2 else F(5)
        assert gram(D,D)==expected,(pair,i,j,gram(D,D),expected)
        for xy in D:
            if xy in owners:
                assert i==2 and j==3 and pair==12 and owners[xy]==(3,0,1) and xy[0]==xy[1] and not xy[0]%16
            owners[xy]=(pair,i,j)
assert gram(row(3,0,1),row(12,2,3))==8
print('132 wedge rows, only shared vacuum entries, normalized overlap 8')
