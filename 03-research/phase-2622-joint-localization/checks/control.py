from fractions import Fraction as F
from math import comb
# Polynomial coefficients in increasing degree
class P(list):
    def __add__(s,t):
        if not isinstance(t,P):t=P([t])
        return P([(s[i] if i<len(s) else 0)+(t[i] if i<len(t) else 0) for i in range(max(len(s),len(t)))])
    __radd__=__add__
    def __neg__(s):return P([-x for x in s])
    def __sub__(s,t):return s+-t
    def __rsub__(s,t):return -s+t
    def __mul__(s,t):
        if not isinstance(t,P):t=P([t])
        r=P([0]*(len(s)+len(t)-1))
        for i,x in enumerate(s):
            for j,y in enumerate(t):r[i+j]+=x*y
        return r
    __rmul__=__mul__
def positive(p,n=512):
    assert len(p)<=n+1
    assert all(sum(x*F(comb(i,k),comb(n,k)) for k,x in enumerate(p) if k<=i)>0 for i in range(n+1))
z=P([0,1])
x=2*z-1
a=F(2,25)
D=1+a*x
E=D*D-2*a*a*(1+x)
b=a*(D-a)
t=1-x*x
h=-b*(1+x)
r=E-b*t
hx=-a*a*(1+x)-b
rx=2*a*D-2*a*a-a*a*t+2*b*x
M=h*h*t+r*r
G=M+h*rx*t-r*(hx*t-h*x)
positive(M)
positive(M-F(842,1000)*E*D*D*D)
positive(G)
positive(F(1093,1000)*M-G)
# flip physical x by reversing h arguments via z -> 1-z
def reflect(p):
    r=P([0])
    for c in reversed(p):r=r*(1-z)+c
    return r
positive(G*reflect(M)+reflect(G)*M-2*F(928,1000)*M*reflect(M))
def dual(w,g,b,l,s):
    k=F(1,2)
    positive(w-8*b*g*(2-3*k+4*k*z)-4*b*b/l*(1-z)*(1+k*z)*(1+k*z),512)
    return (8*b*s,l)
c,l=dual(1,1,F(11,1000),F(513,10**6),1)
u,m=dual(F(842,1000),F(1093,1000),F(9,1000),F(413,10**6),F(928,1000))
q=F(96,625)
w=[comb(5,j)*q**j*(1-q)**(5-j) for j in range(6)]
Q=[0,1,F(1857375,10**6),F(2622582,10**6),F(3298917,10**6),F(3905998,10**6)]
v=F(2,5)
J=sum(x*y for x,y in zip(w,Q))
scale=98*v**4/(1+5*q)
def bound(N):
    A=(N+12)*q/196*max(1,scale*J)
    loss=(w[1]*(1-a*a)+w[2]*F(849,1000))*(c-l*A)+w[2]*(u-m*A)
    return scale*(J-loss)
print('100000 upper ppm',int(bound(100000)*10**6)+1)
print('excluded through',int((1-bound(0))/(bound(1)-bound(0))))
assert bound(88599)<1<=bound(88600)
assert 1004267<bound(100000)*10**6<1004268
