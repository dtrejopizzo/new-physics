"""Integer enclosures. Each pair bounds a real times S."""
from itertools import combinations
from math import isqrt
from fractions import Fraction as F
S=10**24
def c(x,y=1):
    return x*S//y,-((-x*S)//y)
def add(*args):return tuple(map(sum,zip(*args)))
def neg(a):return -a[1],-a[0]
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z)//S,-((-max(z))//S)
def scale(a,x,y=1):return mul(a,c(x,y))
def root(a):
    assert a[1]>=0
    return isqrt(max(0,a[0])*S),isqrt(a[1]*S)+1
def eig(t,d):
    return scale(add(t,root(add(mul(t,t),scale(d,-4)))),1,2)
r=root(c(2))
cos=[c(1),scale(root(add(c(2),r)),1,2),scale(r,1,2),
     scale(root(add(c(2),neg(r))),1,2),c(0)]
cos+=list(map(neg,cos[-2::-1]))
cos+=cos[-2:0:-1]
def div(a,b):
    assert b[0]>0
    return mul(a,(S*S//b[1],-(-S*S//b[0])))
def cm(a,b):
    x,y=a
    z,w=b
    return add(mul(x,z),neg(mul(y,w))),add(mul(x,w),mul(y,z))
def ca(*args):return tuple(add(*t) for t in zip(*args))
def sc(x,r):return tuple(mul(z,r) for z in x)
def dot(a,b):return ca(*(cm((x,neg(y)),z) for (x,y),z in zip(a,b)))
def unit(a):
    r=div(c(1),root(dot(a,a)[0]))
    return [sc(x,r) for x in a]
def kernel(o,i):
    return sc(ca(*[(cos[k*i%16],cos[(4-k*i)%16]) for k in range(o,16)]),c(1,16))
def data(j,x,y):
    V,G=[[[kernel(o,i-t) for i in range(16)] for t in (0,j)] for o in (6,2)]
    def B(V,G,u):
        l=sc(dot(G[0],u),x)
        r=sc(dot(G[1],u),y)
        return [ca(cm(a,l),cm(b,r)) for a,b in zip(*V)]
    v=dot(*V)
    g=dot(*G)
    vg=dot([v],[g])[0]
    L=c(35,64)
    t=add(mul(L,add(mul(x,x),mul(y,y))),scale(mul(mul(x,y),vg),2))
    D=mul(add(c(25,64),neg(dot([v],[v])[0])),add(c(49,64),neg(dot([g],[g])[0])))
    m=eig(t,mul(D,mul(mul(x,x),mul(y,y))))
    n=add(t,neg(m))
    assert m[0]>n[1]>n[0]>0
    k=root(div(n,m))
    h=B(V,G,B(G,V,V[0]))
    def singular(r):
        a=unit([ca(u,sc(v,neg(r))) for u,v in zip(h,V[0])])
        return a,unit(B(G,V,a))
    a,b=singular(n)
    f,e=singular(m)
    w=[cm(i,l) for i,l in zip(a,b)]
    z=[ca(cm(i,l),sc(cm(s,t),c(-1))) for i,l,s,t in zip(a,e,b,f)]
    K=[cm(kernel(6,i),kernel(2,i)) for i in range(16)]
    Kw=[ca(*(cm(K[(i-j)%16],v) for j,v in enumerate(w))) for i in range(16)]
    d0=dot(w,w)[0]
    w2=[cm(i,l) for i,l in zip(f,e)]
    ov=dot(w,w2)
    rho=div(dot([ov],[ov])[0],d0)
    return m,k,div(dot(w,Kw)[0],d0),d0,scale(dot(z,z)[0],1,4),rho
def sq(x):return mul(x,x)
def cap(d,e,D):
    return sq(div(add(root(mul(d,e)),root(mul(add(D,neg(d)),add(D,neg(e))))),D))[1]
def absolute(x):return (0,max(-x[0],x[1]))
def bound(m,k,eff,d0,E,rho,N,equal):
    m0=scale(m,9,25) if equal else m
    qfac=c(1) if equal else c(2,3)
    h2=scale(m0,4,9)
    base=scale(m0,100,27) # 2p/q^3
    gap=root(add(eff,neg(d0),neg(rho)))
    D=c(5,8)
    best=origin=0
    for i in range(N):
        d=(5*S*i//(8*N),-(-5*S*(i+1)//(8*N)))
        B=div(c(1),add(c(1),scale(d,2,3)))
        A=scale(add(div(c(1),add(c(1),neg(d))),div(c(1),add(c(1),scale(d,-4,9))),scale(B,1,12)),12,25)
        U=min(S,cap(d,E,D)) if d[0]>E[1] else S
        V=min(S,cap(d,d0,eff)) if d[1]<d0[0] else S
        lo=0
        hi=V
        for _ in range(16):
            mid=(lo+hi)//2
            x=(mid,mid)
            lhs=root(mul(d0,x))
            rhs=add(root(d),mul(root(rho),add(c(1),neg(root(x)))),mul(gap,root(add(c(1),neg(x)))))
            if lhs[0]>rhs[1]:hi=mid
            else:lo=mid
        V=hi
        t=scale(add(c(1),neg(d)),4,25)
        z=add(c(1,5),t)
        h=add(c(2,5),neg(t))
        cross=absolute(add(div(c(2,5),t),neg(div(c(3,5),z)),neg(div(c(1,5),h))))
        cubic=absolute(add(div(c(8,125),sq(t)),neg(div(c(27,125),sq(z))),div(c(1,500),sq(h))))
        lin=add(scale(mul(cross,mul(t,qfac)),4),scale(div(h2,sq(h)),3,5))
        for u,v in [(0,0),(U,0),(0,V),(U,min(V,S-U)),(min(U,S-V),V)]:
            rest=S-u-v
            h=mul(add(c(1),neg(k)),(S-v,S-v))
            s=add(c(1),neg(h),scale(sq(h),1,2))
            for null in (False,True):
                r=scale(add(c(1),k),u,2*S)
                if null:
                    C=add(r,c(rest,2*S))
                    J=add(s,neg(scale(sq(k),rest,2*S)))
                else:
                    C=add(r,scale(add(c(1),neg(k)),rest,2*S))
                    J=s
                val=add(mul(B,J),mul(add(A,neg(B)),sq(C)))
                origin=max(origin,val[1])
                g=scale(mul(root(h2),C),2)
                slope=div(mul(g,add(lin,mul(cubic,sq(g)))),base)
                best=max(best,add(val,scale(slope,1,25))[1])
    return [(z,z) for z in (origin,best)]

for j in range(1,9):
    T=[c(0),c(0)]
    for x,y,factor in [(c(1),c(1),c(16,25)),(c(3,5),c(-2,5),c(8,3))]:
        if j==8 and x==c(1):
            # Weighted sites have equal magnitudes. Use the two site-local pairs.
            vals=c(35,64),c(1),c(5,8),c(619,1120),c(0),c(0)
        elif j==8:
            vals=c(35*9,64*25),c(2,3),c(5,8),c(619,1120),c(1,1120),c(0)
        else:
            vals=data(j,x,y)
        Q=bound(*vals,1024 if j==1 else 256,x==c(1))
        T=[add(t,mul(factor,mul(vals[0],b))) for t,b in zip(T,Q)]
    print(j,*[-(-2*t[1]*10**6//(3*S)) for t in T])
    assert 2*T[0][1]*10000<=5904*3*S and 2*T[1][1]*10000<=5964*3*S
R=F(1,25)
cap0=F(5904,10000)
error=cap0+(4+(8+4*R+(2+R)**2)*cap0)/(1-R)**2
blocks=1400000
average=cap0+F(6,2000)+error*R**2/4
den=average+24/(blocks*R**2)
assert den<F(6093,10000)<4/F(6557,1000)
assert F(6387,1000)*cap0<4*F(971,1000)**2
assert F(657,100)*cap0<4*F(985,1000)**2
print('quadratic bound',error,'A scaled risk lower',4/den)
p0=F(2,5)
I=F(2,3)*F(118861214,129833825)
A=F(2,3)*F(90945,100000)
class Box:
    def __init__(self,l,h=None):
        self.l=F(l)
        self.h=F(h) if h is not None else self.l
        assert self.l<=self.h
    def __add__(self,b):
        b=box(b)
        return Box(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return Box(-self.h,-self.l)
    def __sub__(self,b):return self+-box(b)
    def __rsub__(self,b):return box(b)+-self
    def __mul__(self,b):
        b=box(b)
        z=[i*j for i in (self.l,self.h) for j in (b.l,b.h)]
        return Box(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=box(b)
        assert b.l>0
        return self*Box(1/b.h,1/b.l)
    def __rtruediv__(self,b):return box(b)/self
def box(x):return x if isinstance(x,Box) else Box(x)
def certify(p,center=False):
    q=1-p
    G=H=J=D=V=0
    for R,S,i,j,w in [(0,0,0,0,q*q),(0,0,1,1,p*p),(F(1,2),F(39,10),1,0,2*p*q)]:
        a,b=F(1,4),F(3,4)
        norm=(1+a*R*R)*(1+b*S*S)
        m,n=[(t+a*R)*(t+b*S)/2 for t in (1,-1)]
        d=(m*m+n*n)/norm
        def response(x):return x/(1-x)*((i-x)*m+(j-x)*n)
        h=response(p0)/(p0*(1-p0)+p0*p0*d)
        u=response(p)
        deriv=((i-p)*m+(j-p)*n)/(q*q)-p/q*(m+n)
        c=p*q+p*p*d
        l=2*p*p/(q*q)*(i-p)*(j-p)*m*n/norm
        T=2*h*u/norm
        assert T.l>0 and l.l>0
        if i==j==1:
            assert d==F(1,2) and 2*m*n/norm==1-d
        else:
            assert (p*p*(1-d)-l).l>=0
        G+=w*T
        D+=2*w*h*deriv/norm
        H+=2*w*h*h*l/norm
        V+=2*w*h*h*c/norm
        J+=w*T*T
    ratio=G/I
    bias=max(abs(1-ratio.l),abs(1-ratio.h))
    assert 4*H.h/I**2-2*ratio.l**2+blocks*bias**2<0
    assert 4*V.h/I**2<F(6557,1000)
for i in range(-10,10):
    certify(Box(p0+F(i,100000),p0+F(i+1,100000)))
print('B scaled risk below 6.557 over nuisance interval')
