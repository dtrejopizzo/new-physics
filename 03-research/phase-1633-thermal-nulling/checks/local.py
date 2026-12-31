from fractions import Fraction as F
from itertools import product
N=100000
M=4*N
L=2*M
K=32
d=F(1,1250)
a=1-d
r=F(1,10**6)
assert F(4,K)**8+F(1,2**100)<r and K*L//4>100
freeze=2/(M*d)
assert freeze==F(1,160)
leak=freeze+(1+freeze)*F(2,K)**4+F(1,25000)/(1-r)
assert leak**2<F(4,100000)
p=144
s=36*(16+8*K*4)*L+p*20000
c=F(9,2)
ds=c*s+c**3*p**3/2
assert ds<170000*L and s<38000*L
print("cells",M,"carrier",K*L,"slew bounds",s,ds,"leakage ppm ceil",-(-10**6*leak**2//1))
for t in (F(9,10),F(19,20)):
    assert t/(F(999,1000)*a-t)<c*c
    nu=t*d/a*r
    b=t+nu
    beta=(b*(1-nu)+(1-b)*nu)**8
    risk=1920*beta/(25000*t**16)
    print(t,"risk billionths ceil",-(-10**9*risk//1))
# Rational cube slice proxy: two real constraints on eight disjoint cells.
A=[[1,0,1,0,1,0,1,0],[0,1,0,-1,0,1,0,-1]]
x=[1,1,-1,1,-1,-1,1,-1]
assert all(sum(a*b for a,b in zip(row,x))==0 for row in A)
# Exercise complex phase cancellation by a real 2x2 covariance compression.
u,v,w=F(1,100),F(1,2),F(1,20)
assert u*v>w*w
y=(F(1,8)-u)/(v-u)
assert (1-y)*u+y*v==F(1,8)
print("proxy section and imaginary relative phase",y)
