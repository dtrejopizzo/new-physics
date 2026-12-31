from fractions import Fraction as Q
from math import isqrt
l,h=Q(1,15),Q(1,12)
N,L=100000,12600
def root_bound(x):
    scale=10**12
    return Q(isqrt((x.numerator*scale**2)//x.denominator)+1,scale)
x=(2*l*N-L)**2/(4*l*N)
term=total=Q(1)
for i in range(1,61):
    term*=x/i
    total+=term
def bound(d,s):
    q=d/(8+d)
    K=(1+q*q)/(1-q*q)
    main=root_bound(Q(1,2))*(q+K*h*s/l)+K*root_bound(Q(1,2*L))
    return root_bound(main**2+1/(2*total))
for i in range(1001):
    d=Q(i,1000)
    q=d/(8+d)
    assert l*(1+q)==(l+d*(h-l))*(1-q)
    u=d/9
    assert (1+u)*(1-2*u/(1+u))==1-u and 2*u/(1+u)<=Q(1,5)
r=bound(Q(1,50),Q(1,1000))
assert r<Q(91,10000)
print('1001 paired leakage and angular identities; joint RMS upper',r)
for d in (Q(0),Q(1,100),Q(1,50),Q(1,25)):
    ok=[i for i in range(1001) if bound(d,Q(i,100000))<=Q(1,100)]
    print('TV',d,'sufficient angle in units of 1/50000 radian',max(ok))
