from fractions import Fraction as Q
from math import isqrt
from itertools import product
def f(s):return Q(str(s))
b=f(.054); j=1-b; rho=f(.67); L=f(.001278)
assert 1-(f(.243)+f(.094)/2+f(.015))/j>rho
assert f(.978)*(f(.193429)-f(.041))>f(.149)
assert f(1.035)*(f(.193435)+f(.041))<f(.243)
assert f(1.035)*f(.014)<f(.015)
def velocity(r,z):
    H,E,G=f(.0092),f(.017165),f(.0008)
    return f(1.035)*(max(H*(f(1.029)+r),H*(f(1.001)*z+f(.028))+E*r)+G*(f(.515)+r))
def allowed(m,r,v):
    # RHS minus LHS is concave in T.
    return all(m*(v*v/L+T*T)<(1-r)*b*j*rho*(1+m*T/b/(rho+m*T/j))
               for T in (max(0,f(.149)-f(.243)*r),f(.243)*(1+r)))
for n in (5,10,15,20,25,30,40,50,60,70,80,90,95,99):
    r=Q(n,100)
    v=velocity(r,1)
    lo,hi=0,10001
    while hi-lo>1:
        a=(lo+hi)//2
        if allowed(Q(a,10000),r,v):lo=a
        else:hi=a
    print('transverse percent',n,'mass per 10000',lo)
# Global linear bound via Cauchy on z,r.
assert (f(.0092)*f(1.001))**2+f(.017165)**2<f(.0195)**2
v=f(1.035)*(max(f(.0092)*f(2.029),f(.0195)+f(.0092)*f(.028))+f(.0008)*f(1.515))
print('linear coefficient per 10000',int(10000*b*j*rho/(v*v/L+f(.486)**2)))
# Rational tangent: first two rows retained.
def cells(t,v):
    for x in product((0,1),repeat=len(t)):
        B=Q(1)
        for bit in x:B*=b if bit else j
        z=[(bit-b)/(b*j) for bit in x]
        yield B,1+sum(w*u for w,u in zip(t,z)),sum(w*u for w,u in zip(v,z))
def info(rows):return sum(B*d*d/D for B,D,d in rows)
t=[f(.09),f(.08)];v=[f(.008),f(.006)]
for w in (0,f(.0004),-f(.0004)):
    a=f(.04);u=f(.011)
    R=list(cells(t,v))
    three=info(cells(t+[u],v+[w]))
    pair=info(cells([x/(1-a) for x in t],[x/(1-a) for x in v]))
    cond=sum(B*D*(w-u*d/D)**2/((D-u/j)*(D+u/b)*b*j) for B,D,d in R)
    gain=sum(B*a*d*d/(D*(D-a)) for B,D,d in R)
    assert three-info(R)==cond and (1-a)*pair-info(R)==gain
    assert three<max(pair,L)
print('three conditional and reallocation identities exact')
U=[f(.006),f(.005)]
W=[f(.0002),-f(.0001)]
full=info(cells(t+U,v+W))
tail=Q(0)
for B,D,d in R:
    for A,P,h in cells(U,W):
        tail+=B*A*(h-(P-1)*d/D)**2/(D+P-1)
assert full-info(R)==tail
assert sum(x*x/L+y*y for x,y in zip(W,U))<a*b*j*rho
assert full<(1-a)*pair+a*L
print('two-bit tail identity and strict comparison exact')
