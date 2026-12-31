"""Rational box proof for the unrestricted mean."""
from fractions import Fraction as F
alpha,beta=F(43,25),F(71,25)
def w(x):return x/(alpha+(5-alpha)*x)
def odd(x):
    if not x:return F(1)
    if x==1:return F(0)
    r=x/(1-x)
    z=alpha/r+5/(2+r/beta)
    return z/(1+z)
def bound(t,l,h):
    # A cap on all but the largest eigenvalue
    if t>1+3*h or t<0:return None
    v=(F(1,5)+sum(w(min(h,max(F(0),t-1-j*h))) for j in range(3)))/4
    e=min((1-5*v)/(1-3*v),2/(2+F(2,5)*t),1/(1+l/(alpha+F(39,50)*l)))
    if t>=2:e=min(e,2*(4-t)/(F(14,5)*(4-t)+8/alpha*(t-2)))
    return (e+min(e,odd(l)))/2
def line(t):return F(13,20)-F(11,40)*(t-2)
def cover(t,u,l,h,n):
    if 2*l>u:return 1
    b=bound(t,l,h)
    if b is None or b<=line(u):return 1
    assert n>0,(t,u,l,h,b,line(u))
    if u-t>h-l:
        m=(t+u)/2
        return cover(t,m,l,h,n-1)+cover(m,u,l,h,n-1)
    m=(l+h)/2
    return cover(t,u,l,m,n-1)+cover(t,u,m,h,n-1)
assert alpha<=beta
assert line(0)>=1 and line(1)>=F(5,6)
print("leaves",cover(F(1),F(4),F(0),F(1),30))
print("unrestricted",line(2))
