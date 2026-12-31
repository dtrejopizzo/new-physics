"""Rational spectral support planes with a concave tangent certificate."""
from fractions import Fraction as F
from functools import lru_cache
N=1<<17
alpha=F(43,25)
K=F(68,25)+4*F(113,75)-4*F(2,5)
assert K==F(536,75)
@lru_cache(None)
def w(i):return F(25*i,43*N+82*i)
@lru_cache(None)
def pair(i,j):
    s=w(i)+w(j)
    return s/(1-F(5,2)*s)
@lru_cache(None)
def base(i,j):
    X,Y=F(N-i,i),F(N-j,j)
    a=(X+Y)/2
    d=alpha*(Y-X)/(5+2*alpha*a)
    g=min(F(2,3)*(1-d),5/(5+2*K*a))
    assert 0<=d<=1 and g*g<=5*(1-d-g)**2
    L=alpha*(X*(1+d)**2+Y*(1-d)**2)/2+F(5,2)*(d*d+(1-g)**2)+K*a*g*g
    return L,alpha*a,alpha*(X*(1+d)+Y*(1-d))/2,F(5,2)*(1-g+d)
@lru_cache(None)
def extra(i,j,k,l):
    L,A,B,C=base(i,j)
    v=F(0) if l else F(1,2)
    M=(B+v*C)/(2-v)
    H=(A+alpha*(F(N-k,k)+(F(N-l,l) if l else 0))/2+5*v*v)/(2-v)**2
    if M<min(L,H):return (L*H-M*M)/(L+H-2*M)
    return min(L,H)
# Keep the fixed trial chosen at the box center, suppressing an
# inverse weight if its spectral interval touches zero.
def tangent(lo,hi):
    mid=[(i+j)//2 for i,j in zip(lo,hi)]
    if hi[0]==N and lo[1]==0:mid=[N,0,0,0]
    if hi[0]<N and lo[0]==0:mid=[0]*4
    i,j,k,l=mid
    e=2/(2+pair(i,l)+pair(j,k))
    grad=[e*e/2/(1-F(5,2)*(w(x)+w(y)))**2 for x,y in zip(mid,mid[::-1])]
    def test(E,O,der):
        total=E+O-offset
        for a,b,c,G,d in zip(lo,hi,mid,grad,der):
            def val(z):
                reciprocal=(F(N,z)-F(N,c))*d if d else 0
                return (slope*F(z,N)+penalty*F(z*(N-z),N*N)
                        -(w(z)-w(c))*G*E/e+reciprocal)
            u,v=val(a),val(b)
            total+=max(u,v,(u+v)/2+penalty*F((b-a)**2,2*N*N))
        return total<=0
    if test(e,0,[0]*4):return True
    if not lo[1]:return False
    X,Y=F(N-i,i),F(N-j,j)
    a=(X+Y)/2
    d=alpha*(Y-X)/(5+2*alpha*a)
    g=min(F(2,3)*(1-d),5/(5+2*K*a))
    L,A,B,C=base(i,j)
    best=L
    h=t=F(0)
    for u in (0,1):
        if not lo[2+u]:continue
        v=F(1-u,2)
        M=(B+v*C)/(2-v)
        H=(A+alpha*(F(N-k,k)+(F(N-l,l) if u else 0))/2+5*v*v)/(2-v)**2
        lam=(L-M)/(L+H-2*M) if M<min(L,H) else F(H<L)
        Z=L*(1-lam)**2+2*M*lam*(1-lam)+H*lam*lam
        if Z<best:
            best=Z
            h=lam/(2-v-(1-v)*lam)
            t=F(u)
    g*=1-h
    d*=1-h
    coef=[alpha*(1+d)**2+K*g*g,alpha*(1-d)**2+K*g*g,alpha*h*h,alpha*t*h*h]
    der=[z/(4*(1+(1+t)*h/2)**2*(1+best)**2) for z in coef]
    assert 0<=d<=1-h and 0<=g<=F(2,3)*(1-d-h)
    assert best==(sum(z*F(N-q,q) for z,q in zip(coef,mid) if z)/2+
                  F(5,2)*((1-(1+t)*h/2-g)**2+(d+(1-t)*h/2)**2))/(1+(1+t)*h/2)**2
    return test(e/2,best/(2*(1+best)),der)
def rank_check(lo,hi):
    i,j,k,l=lo

    target=offset-slope*F(sum(hi),N)-penalty*F(sum(x*(N-x) for x in hi),N*N)
    e=2/(2+pair(i,l)+pair(j,k))
    if e<=target:return 1
    if j and e<2*target:
        goal=2*target-e
        if base(i,j)[0]*(1-goal)<=goal:return 1
        if k and extra(i,j,k,0)*(1-goal)<=goal:return 1
        if l and extra(i,j,k,l)*(1-goal)<=goal:return 1
    if hi[0]-lo[0]<=N//4 and tangent(lo,hi):return 1
    m=max(range(4),key=lambda a:hi[a]-lo[a])
    assert hi[m]-lo[m]>1,(lo,hi,float(target),float(e))
    c=(lo[m]+hi[m])//2
    return rank_check(lo,hi[:m]+tuple(min(c,x) for x in hi[m:]))+rank_check(tuple(max(c,x) for x in lo[:m+1])+lo[m+1:],hi)
for offset,slope,penalty,hi in [
    (F(1),F(1,6),F(3,100),(N,)*4),
    (F(10,9),F(5,18),F(1,10),(7*N//16,)*4),
    (F(10,9),F(5,18),F(1,10),(N,0,0,0))]:
    assert slope>abs(penalty)
    print("plane",offset,slope,penalty,"upper",hi,"boxes",rank_check((0,)*4,hi))
# Rational example: retained Gram from a two-dimensional identity resolution.
# Each site receives its own rows. The first two site effects do not commute.
def trans(A):return list(zip(*A))
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in trans(B)] for row in A]
def trace(A):return sum(row[i] for i,row in enumerate(A))
def inv(A):
    (a,b),(c,d)=A
    det=a*d-b*c
    assert det>0
    return [[d/det,-b/det],[-c/det,a/det]]
def cross(A,B):
    X=mul(A,trans(B))
    return trace(mul(mul(inv(mul(A,trans(A))),X),trans(X)))
# Split two orthonormal columns using a rational rotation of four rows.
rows=[[F(i==j) for j in range(2)] for i in range(6)]
for i,j in [(0,2),(1,3),(0,4),(2,5),(3,5),(2,3),(1,2),(4,5)]:
    rows[i],rows[j]=([a*x+b*y for x,y in zip(rows[i],rows[j])]
                     for a,b in [(F(3,5),F(4,5)),(F(-4,5),F(3,5))])
assert mul(trans(rows),rows)==[[1,0],[0,1]]
sites=[rows[i:i+2] for i in (0,2,4)]
A,B,C=[mul(trans(S),S) for S in sites]
assert mul(A,B)!=mul(B,A)
cs=[cross(X,Y)+cross(Y,X) for X,Y in [(sites[0],sites[1]),(sites[1],sites[2]),(sites[2],sites[0])]]
assert sum(cs)==4 and all(0<c<2 for c in cs)
print("rank-two edge charges",*cs)
# Complete graph on four sites with one rank-one projection per edge.
eps=F(1,32)
weights=[[] for _ in range(4)]
edges=set()
for a,b,p in [(i,(i+1)%4,1-eps) for i in range(4)]+[(0,2,F(1,2)),(1,3,F(1,2))]:
    edges.add(tuple(sorted((a,b))))
    weights[a].append(p)
    weights[b].append(1-p)
assert len(edges)==6
for v in weights:assert sorted(v)==[eps,F(1,2),1-eps]
i,j,k,l=N-N//32,N//2,N//32,0
e=2/(2+pair(i,l)+pair(j,k))
z=extra(i,j,k,l)
trial=(e+min(e,z/(1+z)))/2
B=F(1,4)+2*eps*(1-eps)
target=F(25,36)
assert trial-target>F(17,1000) and 1-F(3,2)/6-F(3,100)*B>target
assert F(4,5)*B<F(59,100)
print("four-site trial excess over local target",trial-target,"padded mixing",F(4,5)*B)
