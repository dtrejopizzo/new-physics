"""Outward fixed-point intervals. Times and angular rates in aperture units."""
from math import factorial,isqrt
from functools import lru_cache
from fractions import Fraction as F
S=10**20
class I:
    __slots__=('l','h')
    def __init__(self,l,h):
        assert l<=h
        self.l,self.h=l,h
    def __neg__(x):return I(-x.h,-x.l)
    def __add__(x,y):return I(x.l+y.l,x.h+y.h)
    def __sub__(x,y):return x+-y
    def __mul__(x,y):
        z=x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return I(min(z)//S,-(-max(z)//S))
    def __truediv__(x,y):
        assert y.l>0
        return x*I(S*S//y.h,-(-S*S//y.l))
    def root(x):
        assert x.l>=0
        return I(isqrt(x.l*S),isqrt(x.h*S)+1)
    def pos(x):return I(max(0,x.l),max(0,x.h))
def Q(n,d=1):return I(n*S//d,-(-n*S//d))
def atan(n,k):return sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k))
pi=I(314159265358979323846,314159265358979323847)
assert F(pi.l,S)<16*atan(5,18)-4*atan(239,5)
assert F(pi.h,S)>16*atan(5,19)-4*atan(239,4)
one,two=Q(1),Q(2)
g,lam=Q(1,400),Q(99,100)
tiny=I(-1,1)
assert 4**41*S<factorial(41)
def series(x):
    # exp(x) or trig via the respective real Taylor coefficients
    term=one
    si,co,ex=tiny,one+tiny,one+tiny
    for j in range(1,41):
        term=term*x/Q(j)
        ex=ex+term
        val=term if j%4<2 else -term
        if j%2:si=si+val
        else:co=co+val
    return si,co,ex
def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c
@lru_cache(None)
def row(i,n,point):
    x=Q(2*i+1,2*n)
    rad=Q(0 if point else 1,2*n)
    s,c,_=series(pi*x)
    E=series(-g*(one-x))[2]
    z=mul((c,s),(c,s))
    z2=mul(z,z)
    z4=mul(z2,z2)
    z8=mul(z4,z4)
    def integ(k,p):
        w=two*pi*Q(k)
        den=g*g+w*w
        a,b=mul((E-p[0],-p[1]),(-g,-w))
        return a/den,b/den
    q=E-lam*((one-E)/g-integ(1,z)[0])
    p7=integ(7,mul(z8,(z[0],-z[1])))
    p8=integ(8,z8)
    p9=integ(9,mul(z8,z))
    re,im=mul(tuple(lam*((p7[j]+p9[j])/two-p8[j]) for j in (0,1)),(z8[0],-z8[1]))
    # perturb ambient Gram, then rotate the midpoint traceless part
    h=I(-rad.h,rad.h)
    sn=s+pi*h
    cn=c+pi*h
    omega=Q(8)*pi
    radius=g+Q(4)*sn*sn+two*omega*(re*re+im*im).pos().root()
    err=radius*h
    A,B,D=q+re+err,im+err,q-re+err
    det=A*D-B*B
    if det.l<=0 or D.l<=0:return None
    factor=(D/det).root()
    r=two*lam.root()*sn
    a=factor*r
    ap=factor*(two*lam.root()*pi*cn-r*omega*B/D-r*(g+a*a)/two)
    return a,ap,omega*det.root()/D
def test(K,t):
    cap=Q(K)
    tau=Q(t,10000)
    def bound(i,n,pt):
        z=row(i,n,pt)
        if z is None:return None
        a,ap,w=z
        u=a+tau*ap
        v=tau*a*(w-cap).pos()
        return u*u+v*v
    def visit(i,n):
        b=bound(i,n,False)
        if b and b.h<=1024*S:return 1
        b=bound(i,n,True)
        if b and b.l>1024*S:return (2*i+1,2*n)
        assert n<2**32
        l=visit(i*2,n*2)
        if isinstance(l,tuple):return l
        r=visit(i*2+1,n*2)
        if isinstance(r,tuple):return r
        return l+r
    return visit(0,1)
for K in (0,16,64,8000):
    lo,hi=10,10000
    assert isinstance(test(K,lo),int) and isinstance(test(K,hi),tuple)
    while 100*(hi-lo)>lo//2:
        mid=(lo+hi)//2
        if isinstance(test(K,mid),int):lo=mid
        else:hi=mid
    print("K",K,"tau units 1/10000",lo,hi,"cells",test(K,lo),"failure at",test(K,hi),flush=True)
# Ordinary 3 dB pole frequencies at 300 mK and maximal T, in GHz
thermal=F(1380649*3*10**13,10*662607015)
for l,h in ((2252,2262),(4614,4633),(4672,4692)):
    low=thermal*8*10000*S/(2*pi.h*h*10**9)
    high=thermal*8*10000*S/(2*pi.l*l*10**9)
    print("GHz in thousandths",int(1000*low),int(1000*high)+1)
