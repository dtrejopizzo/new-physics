"""Ordered spectral boxes. All endpoints and tests are exact."""
from fractions import Fraction as F
from functools import lru_cache
N=1<<15
alpha,beta=F(43,25),F(71,25)
cap=F(2,3)
assert cap**2<=5*(1-cap)**2
@lru_cache(None)
def w(i):return F(25*i,43*N+82*i)
@lru_cache(None)
def pair(i,j):
    s=w(i)+w(j)
    return s/(1-F(5,2)*s)
@lru_cache(None)
def odd(i,j):
    if not j:return F(1)
    a=(F(N-i,i)+F(N-j,j))/2
    g=min(cap,1/(1+2*beta*a))
    z=alpha*a+F(5,2)*(1-g)**2+5*beta*a*g*g
    return z/(1+z)
def check(lo,hi):
    i,j,k,l=lo
    if j==N and k==N:return 1
    e=2/(2+pair(i,l)+pair(j,k))
    if (e+min(e,odd(i,j)))/2<=F(61,100)-F(3,10)*(F(sum(hi),N)-2):return 1
    m=max(range(4),key=lambda a:hi[a]-lo[a])
    assert hi[m]-lo[m]>1,(lo,hi)
    c=(lo[m]+hi[m])//2
    return check(lo,hi[:m]+tuple(min(c,x) for x in hi[m:]))+check(tuple(max(c,x) for x in lo[:m+1])+lo[m+1:],hi)
print("ordered boxes",check((0,)*4,(N,)*4))
print("ceiling",F(61,100))
