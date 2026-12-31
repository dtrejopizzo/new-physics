from math import isqrt
S=10**14
class I:
    def __init__(self,l,h=None):
        self.l,self.h=(l*S,l*S) if h is None else (l,h)
    def __add__(a,b):
        b=box(b)
        return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a): return I(-a.h,-a.l)
    def __sub__(a,b): return a+-b
    def __rsub__(a,b): return -a+b
    def __mul__(a,b):
        b=box(b)
        p=[x*y for x in (a.l,a.h) for y in (b.l,b.h)]
        return I(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=box(b)
        assert b.l>0
        return a*I(S*S//b.h,-(-S*S//b.l))
    def root(a):
        assert a.l>=0
        return I(isqrt(a.l*S),isqrt(a.h*S)+1)
def box(x): return x if isinstance(x,I) else I(x)
r=I(3).root()
v=(I(57).root()-3)/8
p=1+v
s0=r/2
s1=-I(1)/r
k=(1+p)/r-2*v*v/s0-2*(1-p/2)/r
def margins(u,central):
    s=(1-u*u).root()
    f=u*s
    h=u-I(1)/2
    if not central:
        L,M,y=(I(56)/100,I(101)/100,I(101)/100) if u.h<=S//10 else (I(1),I(1),I(59)/100)
        b=v*(2*u*u-1)
        return [3*r/2-L-M-y,L-2*f,M-p*f,(L-2*f)*(M+p*f)-b*b,
                (L+2*f)*(M-p*f)-b*b,y-(1-v)*f,y-v*v*u*u/L-s*s/M]
    L=2*f+3*h*h/2
    M=s+k*h+3*h*h
    y=3*r/2-L-M
    N=v/2
    s2=-(1+s1*s1)/(s+s0+s1*h)
    sh=s1+h*s2
    fh=s0+u*sh
    f2=sh+s2/2
    A2=4*f2+I(3)/2
    Ah=4*fh+3*h/2
    B2=s2+3-p*f2
    Bh=sh+k+3*h-p*fh
    Eh=-2*v*(u+I(1)/2)
    dm=A2*s0*(1-p/2)+2*s0*B2+Ah*Bh+4*v*v-Eh*Eh
    dp=3*(M+p*f)/2-4*v*v*(u+I(1)/2)*(u+I(1)/2)
    yh=-2*fh-3*h/2-sh-k-3*h
    cross=N*yh-v*fh
    z=k+3*h
    g=M*(-2*s2-2*f2-I(3)/2)-z*z
    return [L,M,y-(1-v)*f,dm,dp,L*y-v*v*u*u,(L*y-v*v*u*u)*g-cross*cross]
def verify(a,b,central):
    vals=margins(I(a,b),central)
    if min(x.l for x in vals)>0:return 1
    assert b-a>1,(a,b,[x.l for x in vals])
    m=(a+b)//2
    return verify(a,m,central)+verify(m,b,central)
for a,b in [(0,1),(1,9),(9,10)]:
    print(a,b,'tenths:',verify(a*S//10,b*S//10,a==1),'intervals')
