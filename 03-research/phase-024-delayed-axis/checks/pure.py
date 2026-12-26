"""Interval calculation for DB3 at h=1/25. No external inputs."""
from math import comb, factorial, isqrt, sqrt
from fractions import Fraction as Q


def require(ok):
    if not ok:
        raise ArithmeticError("displacement certificate failed")


Z = 10**90


def I(x):
    if isinstance(x, B):
        return x
    t = Q(x)*Z
    return B(t//1,-(-t//1))


class B:
    def __init__(self,l,h):
        require(l <= h)
        self.l,self.h=l,h

    def __neg__(self):
        return B(-self.h,-self.l)

    def __add__(self,other):
        b=I(other)
        return B(self.l+b.l,self.h+b.h)

    __radd__=__add__

    def __sub__(self,other):
        return self+-I(other)

    def __rsub__(self,other):
        return I(other)+-self

    def __mul__(self,other):
        b=I(other)
        vals=(self.l*b.l,self.h*b.l,self.l*b.h,self.h*b.h)
        return B(min(vals)//Z,-(-max(vals)//Z))

    __rmul__=__mul__

    def __truediv__(self,other):
        b=I(other)
        require(b.l>0)
        return self*B(Z*Z//b.h,-(-Z*Z//b.l))

    def root(self):
        require(self.h>=0)
        return B(isqrt(max(0,self.l)*Z),isqrt(self.h*Z)+1)

    def absolute(self):
        return B(max(0,self.l,-self.h),max(self.h,-self.l))


def output(key,b):
    d=10**11
    def fmt(k):
        require(k>=0)
        return str(k//d)+"."+str(k%d).zfill(11)
    require(b.h-b.l<Z//10**10)
    print(key,"["+fmt(b.l*d//Z)+", "+fmt(-(-b.h*d//Z))+"]")


def seed(shaped):
    if not shaped:
        return [I(0),I(1)]
    c=[]
    sign=1
    used=Q(0)
    for k in range(89):
        y=Q(comb(2*k,k),8**k)
        c.extend([sign*(I(y)/I(2).root()).root(), I(0)])
        # Subset criterion after multiplying by 2 sqrt(2).
        trial=used+(2*k+1)*y
        if trial*trial <= 2:
            used=trial
            sign=-sign
    return c[:-1]


def amplitudes(shaped,kick):
    # For kick, input phase i^{-n} followed by real translation.
    v=seed(shaped)
    if kick and shaped:
        v=[-q if j%4==2 else q for j,q in enumerate(v)]
    n=len(v)-1
    steps=62
    require(2*(n+steps)<25**2)
    v+=[I(0)]*steps
    result=v[:]
    coeff=[I(Q(i,1250)).root() for i in range(len(v)+1)]
    for k in range(1,steps):
        v=[(coeff[i]*v[i-1]-(coeff[i+1]*v[i+1] if i+1<len(v) else 0))/k
           for i in range(len(v))]
        result=[x+y for x,y in zip(result,v)]
    return result


def point(c,z):
    # Newton is only a proposal. Certify by a tangent on the whole simplex.
    r,m=.2,0.
    for _ in range(55):
        g=r*((1-r)**2-m*m)
        x=1-4*r+3*r*r-m*m
        y=-2*r*m
        t=2*z/sqrt(g)
        gr=-2*(r+c*m)+t*x
        gm=-2*(m+c*r)+t*y
        if max(abs(gr),abs(gm))<2e-14:
            break
        a=-2+t*(-4+6*r-x*x/(2*g))
        b=-2*c+t*(-2*m-x*y/(2*g))
        d=-2+t*(-2*r-y*y/(2*g))
        det=a*d-b*b
        if det<=0:
            break
        u=(b*gm-d*gr)/det
        v=(b*gr-a*gm)/det
        while not (0<r+u<1 and abs(m+v)<1-r-u):
            u*=.5
            v*=.5
        r+=u
        m+=v
    return I(Q(str(r))),I(Q(str(m)))


def triangle(s,c,w,lower,upper):
    if upper.h-lower.l<Z//10**15:
        return B(lower.l,upper.h)
    r,m=point(c.l/s.h,w.h/s.h)
    g=r*((1-r)*(1-r)-m*m)
    require(g.l>0)
    t=g.root()
    value=s*(1-r*r-m*m)-2*c*r*m+4*w*t
    dr=-2*(s*r+c*m)+2*w*(1-4*r+3*r*r-m*m)/t
    dm=-2*(s*m+c*r)-4*w*r*m/t
    # Maximum of the tangent at simplex vertices (1,0),(0,1),(0,-1).
    hi=max((value+dr*(u-r)+dm*(v-m)).root().h
           for u,v in ((1,0),(0,1),(0,-1)) if (value+dr*(u-r)+dm*(v-m)).h>=0)
    return B(max(lower.l,value.root().l),min(upper.h,hi))


def run(shaped):
    print("probe","shaped" if shaped else "one")
    f,g=[amplitudes(shaped,kick) for kick in (False,True)]
    f+=[I(0),I(0)]
    g+=[I(0),I(0)]
    total=[I(0) for _ in range(5)]
    for n in range(len(f)-2):
        u=f[n]*f[n+1]
        v=f[n]*f[n-1]
        x=g[n]*g[n+1]
        y=-g[n]*g[n-1]
        a,b=u*u+v*v,x*x+y*y
        w=(u*y-v*x).absolute()
        s=a+b
        k2=s.root()
        k4=(s+2*w).root()
        k3=triangle(s,a-b,w,k2,k4)
        total=[z+t for z,t in zip(total,(k2/2,k3/2,k4/2,a.root(),b.root()))]
    # Up to here adjacent amplitudes of the reference were set equal to one.
    e=Q(1,2**44)+Q(1,factorial(62))
    # Uniform payoff error for all optimized records.
    err=I(2*e)
    for j,r in (("balanced",I(Q(1,8)).root()),("uniform",I(Q(1,3))),
                ("weak",I(Q(999999,2*10**12)).root())):
        results=[]
        for label,v in zip(("two","three","four","early Q","early P","early"),
                           total+[(total[3]+total[4])/2]):
            answer=I(Q(1,2))+I(Q(4,5))*r*v+B(-err.h,err.h)
            output(j+" "+label, answer)
            results.append(answer)
        require(all(results[i].h<results[i+1].l for i in range(2)))
        require(results[2].h<results[-1].l)


if __name__=="__main__":
    run(False)
    run(True)
    print("PASS")
