from fractions import Fraction as F
from math import isqrt
t,u,eta,xi=map(F,('.9025','.81','.99','.98'))
r=F('.855')
assert t*u==r*r
def floor(a,b):
    x=(t+a)*(1-b)
    y=(u+b)*(1-a)
    i=(1-t-a)*b
    j=(1-u-b)*a
    X,Y=[v*xi+(1-xi)*(v+w)/2 for v,w in [(x,i),(y,j)]]
    c=1-xi*r
    d=(X-Y)**2+4*c*c
    s=10**12
    l=F(isqrt(d.numerator*s*s//d.denominator),s)
    h=l+F(1,s)
    assert l*l<=d<h*h
    low,high=[(2-X-Y+z)/4 for z in (l,h)]
    zmin=c/(2*high-1+X)
    zmax=c/(2*low-1+X)
    assert 0<zmin<=zmax and zmin*zmin*x>=j and y>=zmax*zmax*i
    return low,high
v,a,b,c=[floor(i,j) for i,j in [(0,0),(eta-t,0),(0,eta-u),(eta-t,eta-u)]]
assert F('.16037')<v[0]<v[1]<F('.16038')
assert F('.17407')<a[0]<a[1]<F('.17408')
assert max(v[1],b[1],c[1])<a[0]
m=(t+u)/2
assert 1-(m+xi*(m+2*r))/4==F('.15720625')
print('vacuum (0.16037,0.16038); robust (0.17407,0.17408)')
print('forgotten swap floor 0.15720625; all four witness tests passed')
