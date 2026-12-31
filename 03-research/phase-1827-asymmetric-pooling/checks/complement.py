"""Ordered spectral cover with one or two complementary directions."""
from fractions import Fraction as F
from functools import lru_cache
N=1<<16
alpha,beta=F(43,25),F(71,25)
@lru_cache(None)
def w(i):return F(25*i,43*N+82*i)
@lru_cache(None)
def pair(i,j):
    s=w(i)+w(j)
    return s/(1-F(5,2)*s)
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
def check(lo,hi):
    i,j,k,l=lo
    if 199*sum(lo)>=570*N:return 1
    target=F(3*(4*N-sum(hi)),10*N)
    e=2/(2+pair(i,l)+pair(j,k))
    if e<=target:return 1
    if j and e<2*target:
        goal=2*target-e
        if basic(i,j)[2]*(1-goal)<=goal:return 1
        if k and extra(i,j,k,0)*(1-goal)<=goal:return 1
        if l and extra(i,j,k,l)*(1-goal)<=goal:return 1
    m=max(range(4),key=lambda a:hi[a]-lo[a])
    assert hi[m]-lo[m]>1,(lo,hi,float(target),float(e))
    c=(lo[m]+hi[m])//2
    return check(lo,hi[:m]+tuple(min(c,x) for x in hi[m:]))+check(tuple(max(c,x) for x in lo[:m+1])+lo[m+1:],hi)
print("ordered boxes",check((0,)*4,(N,)*4))
print("mean ceiling",F(3,5))
def compare(i,j,k,l):
    i,j,k,l=[F(t*N,100) for t in (i,j,k,l)]
    e=2/(2+pair(i,l)+pair(j,k))
    def mean(b):return (e+min(e,b/(1+b)))/2
    return mean(basic(i,j)[2]),mean(extra(i,j,k,l))
old,new=compare(90,90,10,10)
assert old>F(5,9)>new
print("BK",old,new)
old,new=compare(100,60,10,0)
assert old>F(69,100)>new
print("singular",old,new)
