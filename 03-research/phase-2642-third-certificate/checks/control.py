from fractions import Fraction as R
from math import isqrt
S=10**24
class I:
    def __init__(self,a,b=None):
        self.l=R(a)
        self.h=R(b) if b is not None else self.l
        assert self.l<=self.h
    def __add__(x,y):
        y=box(y)
        return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x): return I(-x.h,-x.l)
    def __sub__(x,y): return x+-box(y)
    def __rsub__(x,y): return -x+y
    def __mul__(x,y):
        y=box(y)
        v=[a*b for a in (x.l,x.h) for b in (y.l,y.h)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=box(y)
        assert y.l>0
        return x*I(1/y.h,1/y.l)
    def root(x):
        assert x.l>=0
        return I(R(isqrt(int(x.l*S*S)),S),R(isqrt(int(x.h*S*S))+1,S))
def box(x): return x if isinstance(x,I) else I(x)
def show(name,x):
    print(name,'[',int(x.l*10**10//1),-int(-x.h*10**10//1),'] x 10^-10')
def cell(s):
    return I(s,R(s)+R(1,10**19))
pad=I('-0.000000000002','0.000000000002')
H=cell('0.0395829892127709973')+pad
K=cell('0.2258589472823291537')+pad
a=cell('0.0793995638497722407')+pad
b=cell('0.0157708240939010472')+pad
p=cell('0.3779954864742815199')*R(4,5)
F=cell('1.1159803384326351418')
L=(1+H)*(1+K)-a*a-b*b
s=((2+H+K)*(2+H+K)-4*(a*a+b*b)).root()
t=(s+K-H)/(2*L)
u=(s+H-K)/(2*L)
q=(t+u)/2
m=(2+H+K)/s
w=F*((t*(m-t)*u*(m-u)).root()+(t*u*(m*m-1)).root())/(2*t*u)
B=(1+p*F)/2
A=(q*q+4*w*w).root()
gain=p*(A-q)/2
P=B+gain
v=2*w/q
assert 0<v.l<v.h<R(1,2)
def theta(x):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(23))/2
angle=I(theta(v.l)-v.l**47/94,theta(v.h))
for k,x in [('t',t),('u',u),('w',w),('theta rad',angle),('passive',B),('success',P),('gain',gain)]:
    show(k,x)
# Nominal 0.108 rad, common error at most 0.02, phase error 0.2,
# symmetric sign reversal <= 0.025, additional z transmission >= 0.9.
D=R('0.021')
assert angle.l>R('0.107') and angle.h<R('0.109')
h=R('0.9')*R('0.95')*R('0.98')
margin=p*(A-q-2*A*D*D-2*w*(1-h)*R('0.256'))/2
show('robust lower expression',margin)
assert margin.l>R('0.0017')
show('transmission threshold at optimal angle',(q/(A+q)))
# Binomial tails via relative weights, rounding each ratio outward.
N=100000
def weights(prob):
    a,b=prob.numerator,prob.denominator-prob.numerator
    j=(N+1)*a//(a+b)
    grid=10**32
    L=[0]*(N+1)
    U=L.copy()
    L[j]=U[j]=grid
    for step,end in ((1,N),(-1,0)):
        for k in range(j,end,step):
            r,s=((N-k)*a,(k+1)*b) if step==1 else (k*b,(N-k+1)*a)
            L[k+step]=L[k]*r//s
            U[k+step]=(U[k]*r+s-1)//s
    return L,U,sum(L),sum(U)
def tail(W,k):
    l,u,sl,su=W
    return I(R(sum(l[k:]),su),R(sum(u[k:]),sl))
def endpoints(x):
    return weights(R(x.l*10**10//1,10**10)),weights(R(-( -x.h*10**10//1),10**10))
B0,B1=endpoints(B)
P0,P1=endpoints(P)
k=67000
while tail(B1,k).h>R(1,20): k+=1
assert tail(B0,k-1).l>R(1,20)
print('reject at or above',k)
show('size',I(tail(B0,k).l,tail(B1,k).h))
show('power',I(tail(P0,k).l,tail(P1,k).h))
show('upper bracket randomized power',tail(P1,k-1))
assert tail(P1,k-1).h<R('0.8')
