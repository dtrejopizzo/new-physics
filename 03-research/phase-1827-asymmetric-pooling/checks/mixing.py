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

    if penalty<=0 and 5*l>=4*N:return 1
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
for offset,slope,penalty in [(F(5,9)+F(14,25)+F(59,500),F(7,25),F(1,5)),
                              (F(10,9),F(5,18),-F(1,10))]:
    print("plane",offset,slope,penalty,"boxes",rank_check((0,)*4,(N,)*4))
offset,slope,penalty=F(10,9),F(5,18),F(0)
assert alpha/8/F(4,5)<slope
print("leading cap",rank_check((0,)*4,(90*N//128,)*4))
for k,i in [(2,112),(4,16)]:
    print("floor",k,i,"/128",rank_check((i*N//128,)*k+(0,)*(4-k),(N,)*4))
