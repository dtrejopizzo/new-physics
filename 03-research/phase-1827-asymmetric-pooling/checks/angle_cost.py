"""Angular compensation and joint complementary trials."""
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
def rank_check(lo,hi):
    i,j,k,l=lo
    if 199*sum(lo)>=570*N:return 1
    target=F(36*(4*N-sum(hi)),125*N)
    e=2/(2+pair(i,l)+pair(j,k))
    if e<=target:return 1
    if j and e<2*target:
        goal=2*target-e
        if base(i,j)[0]*(1-goal)<=goal:return 1
        if k and extra(i,j,k,0)*(1-goal)<=goal:return 1
        if l and extra(i,j,k,l)*(1-goal)<=goal:return 1
    m=max(range(4),key=lambda a:hi[a]-lo[a])
    assert hi[m]-lo[m]>1,(lo,hi,float(target),float(e))
    c=(lo[m]+hi[m])//2
    return rank_check(lo,hi[:m]+tuple(min(c,x) for x in hi[m:]))+rank_check(tuple(max(c,x) for x in lo[:m+1])+lo[m+1:],hi)
print("rank boxes",rank_check((0,)*4,(N,)*4))
# The two nonzero weights make the independent minimizers feasible.
d=alpha/(5+alpha)
g=5/(5+K)
assert g<=F(2,3)*(1-d)
L=base(N,N//2)[0]
assert L==alpha*(1-d)**2/2+F(5,2)*(d*d+(1-g)**2)+K*g*g/2
E=2/(2+pair(N,0)+pair(N//2,0))
O=L/(1+L)
assert O<E and F(5,18)<(O+E)/5<F(36,125)
print("trial obstruction",(O+E)/5)
print("half budget",F(72,125))
