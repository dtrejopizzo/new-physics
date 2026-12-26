"""One fixed cell versus uniform dither. Standard library, no data inputs."""
from fractions import Fraction as Q
from functools import lru_cache
from math import cos, sin, sqrt, pi, factorial


def require(test, name):
    if not test:
        raise ArithmeticError(name)


D = 10**72
N = 230


class I:
    """Outward closed intervals with integer endpoints in units of 1/D."""
    __slots__ = ('l','h')

    def __init__(self,p,q=None):
        if q is None:
            self.l = (D*p)//1
            self.h = -((-D*p)//1)
        else:
            self.l, self.h = p, q
        require(type(self.l) is int and type(self.h) is int and self.l<=self.h, 'bounds')

    def __neg__(self):
        return I(-self.h,-self.l)

    def __add__(self,b):
        if not isinstance(b,I):
            b = I(b)
        return I(self.l+b.l,self.h+b.h)

    __radd__ = __add__

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return (-self)+b

    def __mul__(self,b):
        if not isinstance(b,I):
            b = I(b)
        vals = (self.l*b.l,self.l*b.h,self.h*b.l,self.h*b.h)
        return I(min(vals)//D,-((-max(vals))//D))

    __rmul__ = __mul__

    def __truediv__(self,b):
        if isinstance(b,int) and b>0:
            return I(self.l//b,-((-self.h)//b))
        if not isinstance(b,I):
            b = I(b)
        if b.h<0:
            return (-self)/(-b)
        require(b.l>0,'denominator')
        return self*I(D**2//b.h,-((-D**2)//b.l))

    def __repr__(self):
        def decimal(k):
            return ('-' if k<0 else '')+str(abs(k)//10**16)+'.'+str(abs(k)%10**16).zfill(16)
        step = D//10**16
        return '['+decimal(self.l//step)+', '+decimal(-((-self.h)//step))+']'


def atan_inv(n):
    def term(k):
        return Q((-1)**k,(2*k+1)*n**(2*k+1))
    low = sum(term(k) for k in range(64))
    return I(low)+I(0,I(term(64)).h)


PI = 16*atan_inv(5)-4*atan_inv(239)
require(3*D<PI.l<PI.h<22*D//7,'Machin')
require(40**N*D<factorial(N),'Taylor remainder')
PAD = I(-1,1)


@lru_cache(None)
def trig(r):
    # sin, cos, Si and Cin at pi*r, terms of degree < N.
    x = PI*r
    require(max(abs(x.l),abs(x.h))<40*D,'series radius')
    s,c,si,ci = I(0),I(1),I(0),I(0)
    term = I(1)
    for k in range(1,N):
        term = term*x/k
        if k%2:
            s = s+term
            si = si+term/k
        else:
            term = -term
            c = c+term
            ci = ci-term/k
    return s+PAD,c+PAD,si+PAD,ci+PAD


def integral(r,a):
    if a==0:
        _,c,si,_ = trig(r)
        return si-(1-c)/(PI*r)
    if a<0:
        return integral(r,-a)
    s,c,_,_ = trig(a)
    _,_,p,q = trig(r+a)
    _,_,m,n = trig(r-a)
    return (s*(p+m)-c*(q-n))/(2*PI*a)


def overlap(b):
    if b==0:
        return I(1)
    return trig(b)[0]/(PI*b*(1-b*b))


def sea(b,d):
    r,a = 10+b+d,b-d
    mix = integral(r+1,a)+integral(r-1,a)+integral(r,a+1)+integral(r,a-1)
    return overlap(a)/2-mix/(2*PI)


def weights(n):
    # Integrals of Lagrange basis polynomials on [0,1] at j/n.
    out = []
    for j in range(n+1):
        p = [Q(1)]
        for k in range(n+1):
            if k!=j:
                p = [(n*a-k*b)/(j-k) for a,b in zip([Q(0)]+p,p+[Q(0)])]
        out.append(sum(v/(k+1) for k,v in enumerate(p)))
    for k in range(n+1):
        require(sum(w*Q(j,n)**k for j,w in enumerate(out))==Q(1,k+1),'moments')
    return out


def certificate():
    n,m = 12,32
    w = weights(n)
    q = Q(2,5)
    ell = sea(Q(0),Q(0))
    require(ell.l>0 and ell.h<D,'fixed leakage')
    off,excess,raw = I(0),I(0),I(0)
    for i in range(m*n+1):
        b = Q(i,n*m)-Q(1,2)
        weight = w[i%n] if i<m*n else 0
        if i and i%n==0:
            weight += w[n]
        h = sea(b,b)
        c = sea(b,Q(0))
        a = overlap(b)
        v = a-c
        signal = v*v/(1-ell)
        require(h.l>0 and signal.l>0 and (h+signal).l<=D,'Pauli consistency')
        off = off+weight*h
        excess = excess+weight*signal
        raw = raw+weight*a*a
    radius = I(q*Q(44,7*m)**(n+1)/factorial(n+1)).h
    require(radius<D//10**19,'quadrature')
    def finish(total):
        return (total*q)/m+I(-radius,radius)
    return q*ell,q*(1-ell),finish(off),finish(excess),finish(raw)


def amplitude(x):
    return 2*sqrt(2)*cos(pi*x)/(pi*(1-4*x*x))

def simpson(y):
    return (y[0]+y[-1]+4*sum(y[1:-1:2])+2*sum(y[2:-1:2]))/3

def reference(n):
    # Direct integration in frequency on 0 <= -nu*T <= n.
    y = [5+i*4/n for i in range(n*n//4+1)]
    g = [amplitude(r) for r in y]
    fixed = simpson([v*v for v in g])*4/n
    bg,excess = [],[]
    for i in range(n+1):
        b = i/n-.5
        row = [amplitude(r+b) for r in y]
        bg.append(simpson([v*v for v in row])*4/n)
        cross = simpson([u*v for u,v in zip(g,row)])*4/n
        full = sin(pi*b)/(pi*b*(1-b*b)) if b else 1.
        excess.append((full-cross)**2/(1-fixed))
    return [.4*x for x in (fixed,1-fixed,simpson(bg)/n,simpson(excess)/n)]

def elementary():
    p,r = Q(31415,10000),Q(31416,10000)
    require(p*D<PI.l and PI.h<r*D,'pi brackets')
    q,limit = Q(2,5),Q(1,5000)
    y = Q(9,2)
    require(8/(3*p*p*(4-1/(y*y))**2*y**3)<limit,'leakage')
    m2 = Q(1,12)-1/(2*p*p)
    u2 = Q(1,12)-1/(2*r*r)
    u4 = Q(1,80)-1/(4*r*r)+3/(2*p**4)
    loss = p*p*m2/3-r**4*(2*u4+6*u2*u2)/120
    lower = Q(981,10000)
    require(loss>lower and q*(lower-4*limit)/(1-limit)>Q(389,10000),'analytic gap')
    # log(5/3) below 0.511 by an exponential partial sum.
    require(sum(Q(511,1000)**i/factorial(i) for i in range(7))>Q(5,3),'log price')
    require(Q(511,1000)+Q(244,432)<Q(1038,1000)**2,'command RMS')
    peak = Q(1155,1000)
    require(peak**2>Q(4,3) and peak*Q(23,12)+peak**3/(24*p)<Q(224,100),'peaks')
    require(q*r*r/(6*128**2)<Q(41,10**6),'finite phase grid')
    exponent = 2*320000*Q(3,1000)**2
    require(sum(exponent**k/factorial(k) for k in range(19))>8/Q(26,1000),'sample')
    print('analytic gap > 0.0389, command RMS < 1.038, peaks < 1.155 and 2.24')
    print('128 phase midpoint error < 0.000041, four-cell sampling failure < 0.026')


elementary()
fixed_bg,fixed_add,avg_bg,avg_add,avg_raw = certificate()
require((fixed_add-avg_add).l*10**16>394541834974452*D and
        (fixed_add-avg_add).h*10**16<394541834974453*D,'gap bracket')
for tag,x in [('fixed off',fixed_bg),('fixed on',fixed_bg+fixed_add),
              ('fixed excess',fixed_add),('uniform off',avg_bg),
              ('uniform on',avg_bg+avg_add),('uniform excess',avg_add),
              ('fixed minus uniform excess',fixed_add-avg_add),
              ('uniform unprojected',avg_raw)]:
    print(tag,x)
for n in (64,128):
    errors = [abs(y-x.l/D) for y,x in zip(reference(n),(fixed_bg,fixed_add,avg_bg,avg_add))]
    print('spectral grid',n,'max deviation times 10^9',format(max(errors)*1e9,'.3f'))
    require(max(errors)<2e-8,'independent spectral comparison')
