"""Exact ordered-box comparison with the high-rate independent line."""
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
def odd(i,j):
    if not j:return F(1)
    x,y=F(N-i,i),F(N-j,j)
    a=(x+y)/2
    d=alpha*(y-x)/(2*(5+alpha*a))
    g=min(F(2,3)*(1-d),5/(5+2*K*a))
    assert 0<=d<=1 and g*g<=5*(1-d-g)**2
    b=alpha*(x*(1+d)**2+y*(1-d)**2)/2+5*d*d+F(5,2)*(1-g)**2+K*a*g*g
    return b/(1+b)
def check(lo,hi):
    i,j,k,l=lo
    if 10*sum(hi)<=13*N or 2*sum(lo)>=3*N:return 1
    e=2/(2+pair(i,l)+pair(j,k))
    target=1-F(sum(hi),6*N)
    if e<target or (e+odd(i,j))/2<target:return 1
    m=max(range(4),key=lambda a:hi[a]-lo[a])
    assert hi[m]-lo[m]>1,(lo,hi,float(target),float(e))
    c=(lo[m]+hi[m])//2
    return check(lo,hi[:m]+tuple(min(c,x) for x in hi[m:]))+check(tuple(max(c,x) for x in lo[:m+1])+lo[m+1:],hi)
assert 5-F(3,10)>F(12,5)*(alpha+F(39,50)*F(3,10))
print("ordered boxes",check((0,)*4,(N,)*4))
beta=K/5
@lru_cache(None)
def basic(i,j):
    a=(F(N-i,i)+F(N-j,j))/2
    g=min(F(2,3),1/(1+2*beta*a))
    D=5*beta*a*g*g
    L=alpha*a+F(5,2)*(1-g)**2+D
    return g,D,L
@lru_cache(None)
def extra(i,j,k,l):
    g,D,L=basic(i,j)
    t=int(l>0)
    u=F(1+t,2)
    B=alpha*(F(N-k,k)+(F(N-l,l) if l else 0))/2
    M=F(5,2)*(1-g)*(u-g)+D
    H=B+D+F(5,4)*((1-g)**2+(t-g)**2)+F(5,8)*(1-t)**2
    h=min(F(1),max(F(0),(M+u*L)/(H+u*M)))
    return (L-2*h*M+h*h*H)/(1+h*u)**2
def rank_check(lo,hi):
    i,j,k,l=lo
    if 199*sum(lo)>=570*N:return 1
    target=F(7*(4*N-sum(hi)),24*N)
    e=2/(2+pair(i,l)+pair(j,k))
    if e<=target:return 1
    if j and e<2*target:
        goal=2*target-e
        if (e+odd(i,j))/2<=target:return 1
        if basic(i,j)[2]*(1-goal)<=goal:return 1
        if k and extra(i,j,k,0)*(1-goal)<=goal:return 1
        if l and extra(i,j,k,l)*(1-goal)<=goal:return 1
    m=max(range(4),key=lambda a:hi[a]-lo[a])
    assert hi[m]-lo[m]>1,(lo,hi,float(target),float(e))
    c=(lo[m]+hi[m])//2
    return rank_check(lo,hi[:m]+tuple(min(c,x) for x in hi[m:]))+rank_check(tuple(max(c,x) for x in lo[:m+1])+lo[m+1:],hi)
print("rank boxes",rank_check((0,)*4,(N,)*4))
# Signed imaginary coefficients for ordinary D and V components.
def lower(word,i):
    assert i in word
    return (-1)**word.index(i),tuple(k for k in word if k!=i)
for branch in (0,2):
    for j in (0,1):
        original=(branch,branch+1)
        replaced=list(original)
        replaced[j]=(2-branch)+j
        phase=1 if branch==0 else -1
        a,left=lower(original,original[j])
        b,right=lower(replaced,replaced[j])
        assert left==right
        # Convert from written wedge to signed donor coordinate.
        D=phase*b*a
        V=phase*lower([replaced[j]],replaced[j])[0]
        assert D==V
        assert F(68,25)*D**2+F(113,75)*4*V**2-F(8,5)*D*V==K
assert F(3,25)*F(4,3)==F(2,5)**2
print("four signed pairs and ordinary majorant OK")
print("half budget",F(7,12),"high rate",(F(3)+2)/6)
