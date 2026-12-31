from fractions import Fraction as Q
from itertools import product
# Coordinates T1,T2,B1,B2,H. Exact first variations including repeated inputs.
def add(x,y):
    return [a+b for a,b in zip(x,y)]
def wedge(x,y):
    return [x[i]*y[j]-x[j]*y[i] for i in range(5) for j in range(i+1,5)]
def mv(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]
F=[[8,0,2,1,1],[0,4,1,2,-1],[2,1,32,0,0],[1,2,0,32,0],[1,-1,0,0,32]]
e=[[int(j==i) for j in range(5)] for i in range(5)]
def reg(x):
    return [0,0,x[2],x[3],0]
count=0
for x,y,h in product(e[:4]+[[1,-1,2,3,0]],e[2:4]+[[0,0,2,-1,0]],(0,1)):
    total=[0]*10
    def head(v):
        return v[:4]+[(1+Q(h,3))*v[4]]
    for j in (2,3):
        def pb(v):
            return [v[j]*a for a in e[j]]
        def N(v):
            return add(head(v),[Q(a,3) for a in pb(v)])
        def op(v):
            return N(mv(F,N(v)))
        total=add(total,add(wedge(op(x),pb(y)),wedge(pb(x),op(y))))
    main=wedge(add(head(mv(F,x)),[32*a for a in reg(x)]),y)
    extra=wedge(reg(x),mv(F,y)[:2]+[0,0,0])
    assert total==add(main,extra)
    if x==y:
        assert not any(total) and any(extra)
    count+=1
print(count,"exterior identities including 4 repeated-register cancellations passed")
