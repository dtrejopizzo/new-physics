from fractions import Fraction as F
b,g,q=F(1,10),F(995,1000),F(16,25)
miss,fp=F(1,1000),F(1,10000)
c=F(9999,10000)*(1-miss)
p=c*q
f=fp*(1-F(9999,10000)*q)/p
es=F(21,100000)+f*(1+b)
ec=F(4,10000)+2*f
L=4/(F(100000)/(1-b*b)+2400/q)
def bound(M,d,mu,lam):
    a=1-d*(1-lam)
    v=4*(3+ec**2)/(1+a)**2-mu**2
    u=4/a**2-mu**2
    H=1/((M+1)*c)+3/((M+1)*(M+2)*c*p)
    n=M-d-1
    S=M*(1-p)**d/((n+1)*(n+2)*c)*(1+3/((n+3)*p))+6/((M+1)*(M+2)*c*p)
    v0=3+ec**2-mu**2
    J=M/((M+1)*(M+2)*c*p)*(1+20/((M+3)*p))
    return v0*H+(u-v0)*S+(v-v0)/d*(2*J)+F(1,10**12)
from math import isqrt
scale=10**12
def root(x):
    k=isqrt(x.numerator*scale**2//x.denominator)
    assert F(k,scale)**2<=x<F(k+1,scale)**2
    return F(k+1,scale)
assert p>F(1,2) and F(1,2)**8000<F(1,10**12)
for k in range(1,92001):
    assert (k+1)*(k+2)<=k*(k+5)
    assert (k+1)*(k+2)<=6*k*k
    assert (k+1)*(k+2)*(k+3)<=k*k*(k+23)
    assert (k+1)*(k+2)<=k*(k+2)+3*k
for lam in (F(999,1000),F(998,1000)):
    for d in range(1,10):
        y=bound(92000,d,0,lam)
        z=bound(8000,d,g*F(99,100)-ec,lam)
        r=root(z+(F(1,100)+ec)**2)
        ratio=(y+(es+b*r)**2)/(g*g*L)
        upper=-(-ratio.numerator*10**6//ratio.denominator)
        print('lambda floor',lam,'cutoff',d,'ratio upper (millionths)',upper)
        if lam==F(999,1000) and d==4: assert upper<999000
        if lam==F(998,1000) and d==6: assert upper<997000
