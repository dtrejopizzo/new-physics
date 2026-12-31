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
        for idx,(a,b,c,G,d) in enumerate(zip(lo,hi,mid,grad,der)):
            def val(z):
                reciprocal=(F(N,z)-F(N,c))*d if d else 0
                return ((slope-(lam0 if idx==0 else 0))*F(z,N)+penalty*F(z*(N-z),N*N)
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

    if 25*l>=24*N:return 1
    if hi[0]<=N//64:return 1
    target=offset+lam0*F(hi[0],N)-slope*F(sum(hi),N)-penalty*F(sum(x*(N-x) for x in hi),N*N)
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

for lam0,penalty in [(F(207,1000),F(0)),(F(1,4),F(1,40)),(F(7,50),-F(1,10))]:
    offset=F(1)
    slope=(1+lam0)/4
    assert slope-lam0>abs(penalty)
    assert 1/(2*alpha+F(164,25*64))>F(1,4)+max(0,penalty)
    assert alpha/8/F(24,25)<F(1,4)-max(0,penalty)
    print(lam0,penalty,'boxes',rank_check((0,)*4,(N,)*4))
threshold=F(1,2)-F(1,18)/F(207,1000)
assert threshold==F(863,3726)
print('D/N cap for gain',threshold)
x,y,z=F(71,100),F(71,100),F(8,100)
d=F(4,5)*(1-x)
b=F(4,5)*sum(v*(1-v) for v in (x,y,z))
assert x+y+z==F(3,2) and x>F(45,64)
assert d>threshold and b<F(59,100)
assert 71+71+8+25*4==2*125
print('Fourier control D/N and mixing',d,b)
assert 2*F(1,8)+2*F(7,8)==2
assert 4*F(1,8)*F(7,8)==F(7,16)
print('isotropic control upper',F(1,2)-F(7,16*40))
p=F(13,50)
assert F(1,10)+F(64,9*45)<p
assert F(16,9*7)<p
assert F(1,12)*F(16,9)-F(3,100)<p
for n in range(1,25):
    for j in range(n+1):
        # 6n copies with 2j three-copy blocks and 3(n-j) pairs
        N0=6*n
        assert 2*j*6+3*(n-j)*4==2*N0
        A=F(2*j*2*3,4*N0)
        J=(2*j*2*F(5,6)+3*(n-j))/N0
        assert A==F(j,2*n) and J==F(1,2)+A/9
print('zero-mixing stability and direct-sum controls OK')
