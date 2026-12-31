from fractions import Fraction as F
from math import comb

def poly(b,q):
    p=F(1,4)+4*b**4
    m=F(1,2)-p
    X=1-p-m*q
    Y=m+p*q
    return (X*X-Y*Y)**2-8*b**4*(1-2*q*q)*X*X

def split(v):
    left,right=[],[]
    while v:
        left.append(v[0])
        right.append(v[-1])
        v=[(x+y)/2 for x,y in zip(v,v[1:])]
    return left,right[::-1]

def witness(b):
    # degree-four Bernstein coefficients on [0,1] via forward differences
    # use values at 0,1/4,1/2,3/4,1 and exact elimination
    rows=[]
    for j in range(5):
        q=F(j,4)
        rows.append([comb(4,i)*q**i*(1-q)**(4-i) for i in range(5)]+[poly(b,q)])
    for i in range(5):
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for j in range(5):
            if j!=i:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    todo=[([row[-1] for row in rows],F(0),F(1))]
    while todo:
        v,l,h=todo.pop()
        if min(v)>0:
            continue
        mid=(l+h)/2
        if 2*mid**2<1 and poly(b,mid)<0:
            return mid
        assert h-l>F(1,2**60)
        a,c=split(v)
        todo.extend([(a,l,mid),(c,mid,h)])
    return None

lo,hi=430000000000,440000000000
while hi-lo>1:
    mid=(lo+hi)//2
    if witness(F(mid,10**12)) is None:
        lo=mid
    else:
        hi=mid
assert witness(F(lo,10**12)) is None
q=witness(F(hi,10**12))
assert q is not None
print('strict switch bounds in trillionths',lo,hi,'upper witness',q)
assert poly(F(44,100),F(9,25))<0
