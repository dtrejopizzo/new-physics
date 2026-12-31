from itertools import combinations,product
from fractions import Fraction as F
def det(A):
    if not A:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]) if x)
def word(g,R):
    def row(a,r,b):
        return [(-1)**(r*(j//2))*(int(b[j]==a) if a<2 else (-1)**((a-2)*b[j]+j%2)) for j in range(2*g)]
    v={b:det([row(a,r,b) for a,r in R]) for b in product(range(2),repeat=2*g)}
    p=sum(x*x for x in v.values())
    dx=sum(x*x*(2*g-2*sum(b)) for b,x in v.items())
    dy=sum(x*v[b[:j]+(1-b[j],)+b[j+1:]] for b,x in v.items() for j in range(2*g))
    c=tuple(sum(a==i for a,r in R) for i in range(4))
    return p,dx,dy,c,(4*g)**(2*g)*2**sum(c[2:])
g=2
I=F(0);mass=F(0);res=F(0); totals={}; examples=set()
for R in combinations(product(range(4),range(g)),2*g):
    p,x,y,c,d=word(g,R)
    if not p:continue
    mass+=F(p,d)
    I+=F(x*x+y*y,p*d)
    X=c[0]-c[1]
    D=sum((2,j) in R and (3,j) in R for j in range(g))
    res+=F(3*x-4*p*X,3*d)*X*(D-F(g,4))
    if c==(2,0,1,1):examples.add(F(x,p))
    old=totals.get(c,(0,0,0))
    totals[c]=tuple(a+F(b,d) for a,b in zip(old,(p,x,y)))
assert mass==1 and I==F(163,30) and res==-F(1,12)
assert examples=={F(2),F(16,5)}
assert sum((x*x+y*y)/p for p,x,y in totals.values())==F(16,3)
print('mass, full trace, total trace, residual',mass,I,F(16,3),res)
# One pair in a common spin basis: weights and first derivatives.
rows=[(1,1,0,2,4),(-1,0,1,2,-4),(1,0,1,1,0),(-1,1,0,1,0),(0,1,1,1,0),(0,0,0,1,0)]
for g in range(2,6):
    r=v=F(0)
    for z in product(rows,repeat=g):
        X,A,B=[sum(u[i] for u in z) for i in range(3)]
        p=F(1)
        for u in z:p*=F(u[3],8)
        r+=p*(sum(F(u[4],u[3]) for u in z)-F(4*X,3))*X*(F(A*B,g)-F(g,4))
        v+=p*X*X*(A-F(g,2))**2
    assert r==-F(g-1,12)
    assert v==F(3*g,16)+F(7*g*(g-1),32)
    print('pairs, residual, mixed moment',g,r,v)
