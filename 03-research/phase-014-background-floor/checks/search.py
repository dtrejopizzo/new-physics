"""Full-law background screen. Borrowed core from 013 extend.py. Interval input core from phase 012 search.py."""
from fractions import Fraction as Fr
from math import comb, factorial, isqrt

D = 10**340
STEP = D // 10**19
R = range(2)


def check(test, why):
    if not test:
        raise ArithmeticError(why)


class I:
    """Closed real interval with endpoints stored in units of 1/D."""
    __slots__ = ('lo', 'hi')

    def __init__(self, a, b=None):
        self.lo, self.hi = (a*D, a*D) if b is None else (a, b)
        check(type(self.lo) is int and type(self.hi) is int and self.lo <= self.hi, 'bounds')

    def __add__(x, y):
        if isinstance(y, int):
            return I(x.lo+y*D, x.hi+y*D)
        return I(x.lo+y.lo, x.hi+y.hi)

    __radd__ = __add__

    def __neg__(x):
        return I(-x.hi, -x.lo)

    def __sub__(x, y):
        return x + (-y)

    def __rsub__(x, y):
        return (-x) + y

    def __mul__(x, y):
        if isinstance(y, int):
            return I(x.lo*y, x.hi*y) if y >= 0 else I(x.hi*y, x.lo*y)
        v = (x.lo*y.lo, x.lo*y.hi, x.hi*y.lo, x.hi*y.hi)
        return I(min(v)//D, -(-max(v)//D))

    __rmul__ = __mul__

    def __truediv__(x, y):
        if isinstance(y, int):
            check(y > 0, 'integer divisor')
            return I(x.lo//y, -(-x.hi//y))
        check(y.lo > 0, 'interval divisor')
        return x * I(D**2//y.hi, -(-D**2//y.lo))

    def sqrt(x):
        check(x.lo >= 0, 'square root')
        return I(isqrt(D*x.lo), isqrt(D*x.hi)+1)

    def point(x):
        a = (x.lo+x.hi+STEP)//(2*STEP)*STEP
        return I(a, a)

    def __repr__(x):
        def fmt(k):
            return ('-' if k < 0 else '') + str(abs(k)//10**19) + '.' + str(abs(k)%10**19).zfill(19)
        return '['+fmt(x.lo//STEP)+', '+fmt(-(-x.hi//STEP))+']'


def log_series(x):
    z = (x-1)/(x+1)
    check(max(z.hi, -z.lo)*2 < D, 'log argument')
    s = I(0)
    for i in reversed(range(400)):
        s = I(2)/(2*i+1)+z*z*s
    return z*s + I(-1, 1)


LOG2 = log_series(I(2))


def ln(x):
    check(x.lo > 0, 'log domain')
    power = x.lo.bit_length()-D.bit_length()
    reduced = x/(2**power) if power >= 0 else x*2**(-power)
    return log_series(reduced) + power*LOG2


def atan(n):
    # first omitted term below one unit
    return sum(I((-1)**k)/((2*k+1)*n**(2*k+1)) for k in range(270)) + I(-1, 1)


PI = 16*atan(5)-4*atan(239)
ETA = I(4)/5
SQ = I(2).sqrt()


class Z:
    __slots__ = ('x', 'y')

    def __init__(self, x, y=0):
        self.x = I(x) if isinstance(x, int) else x
        self.y = I(y) if isinstance(y, int) else y

    def __neg__(a):
        return Z(-a.x, -a.y)

    def __add__(a, b):
        return Z(a.x+b.x, a.y+b.y) if isinstance(b, Z) else Z(a.x+b, a.y)

    __radd__ = __add__

    def __sub__(a, b):
        return a + (-b)

    def __mul__(a, b):
        if isinstance(b, Z):
            return Z(a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x)
        return Z(a.x*b, a.y*b)

    def __truediv__(a, b):
        if isinstance(b, Z):
            return a*b.star()/b.norm()
        return Z(a.x/b, a.y/b)

    def star(a):
        return Z(a.x, -a.y)

    def norm(a):
        return a.x*a.x+a.y*a.y

    def real(a):
        check(a.y.lo <= 0 <= a.y.hi, 'imaginary residue')
        return a.x

    def point(a):
        return Z(a.x.point(), a.y.point())

    def __repr__(a):
        return f'{a.x} + i {a.y}'


def mat(fn):
    return [[fn(i, j) for j in R] for i in R]


def adj(a):
    return mat(lambda i,j: a[j][i].star())


def times(a, b):
    return mat(lambda i,j: sum(a[i][k]*b[k][j] for k in range(len(b))))


def form(a, b):
    return times(adj(b), times(a, b))


def det(a):
    return (a[0][0]*a[1][1]-a[0][1]*a[1][0]).real()


ID = mat(lambda i,j: Z(int(i == j)))
E = [[Z(1)/SQ, Z(1)/SQ], [Z(0, 1)/SQ, Z(0, -1)/SQ]]


def coefficients(kind):
    # Restricted raw profiles. Same rational construction as phase 003.
    p = Fr("3.1415926535897932384626433832795028841971")
    check(p < Fr(PI.lo,D) < Fr(PI.hi,D) < p+Fr(1,10**40), 'pi')
    check(2*(Fr(5**70,factorial(70))+2*Fr(7**71,factorial(71))+Fr(4,10**40))
          + Fr(71,10**36) < Fr(1,10**30), 'Taylor budget')
    terms = [(-1)**j*(p*kind/2)**(2*j)/factorial(2*j) for j in range(35)]
    m = [sum(t*Fr(2,i+2*j+1) for j,t in enumerate(terms)) if i%2 == 0 else Fr(0)
         for i in range(71)]
    arr = []
    for n in range(71):
        v = p**n/factorial(n)*sum(comb(n,i)*Fr(21,20)**(n-i)*m[i] for i in range(n+1))
        arr.append(I(v*10**36//1)/10**36)
    return arr



N = 21
indices = range(N)
W = [(PI*(i+1))*(PI*(i+1)) for i in indices]


def si(k):
    x = PI*k
    term = x
    s = term
    for m in range(1, 1400):
        term = -term*x*x/((2*m)*(2*m+1))
        add = term/(2*m+1)
        if 2*m > 4*k and max(add.hi, -add.lo) < D//10**55:
            return s+I(-D//10**55, D//10**55)
        s = s+add
    raise ArithmeticError("Si remainder")


def signal(j):
    a = coefficients(j)
    def projection(k):
        p = Z(1)
        t = Z(0)
        value = I(0)
        for r in range(71):
            # Integral (-iy)^r exp(i k pi s), y=2s-1.
            t = ((p*((-1)**k)-p.star())*Z(0,-1)+t*(2*r))/(PI*k)
            if r%2:
                value = value+t.x*a[r]
            else:
                value = value+t.y*a[r]
            p = p*Z(0,-1)
        # For odd r t.x is the negative of the imaginary part of the sine integral.
        return (Z(0,-value) if k%2 == 0 else Z(value))*SQ
    # parity under reflection makes the other component zero
    eps = I(-D//10**30, D//10**30)
    return [projection(i+1)+Z(eps,eps) for i in indices]


def sea():
    ints = [si(i+1) for i in indices]
    def entry(n,m):
        if n == m:
            return Z(I(1)/2)
        if (n+m)%2 == 0:
            return Z(0)
        top = -2*(n*ints[m-1]+m*ints[n-1])
        return Z(0,top/(PI*PI*(n*n-m*m))) if n>m else entry(m,n).star()
    return [[entry(i+1,j+1) for j in indices] for i in indices]




from math import sqrt
def to_f(z):
    return (z.lo+z.hi)/(2*D)
def prod_r(x,y):
    return sum(i*j for i,j in zip(x,y))
def ortho(x,y):
    r=sqrt(prod_r(x,x))
    if r<1.e-8: raise ValueError
    x=[i/r for i in x]
    c=prod_r(x,y)
    y=[i-c*j for i,j in zip(y,x)]
    s=sqrt(prod_r(y,y))
    if s<1.e-8: raise ValueError
    return x,[i/s for i in y]
phase=[Z(0,1) if i%2 else Z(1) for i in indices]
sea_mat=sea()
ps=[[to_f((p.star()*f).real()) for p,f in zip(phase,signal(j))] for j in (1,3)]
A=[[to_f((phase[i].star()*sea_mat[i][j]*phase[j]).real()) for j in indices] for i in indices]
from math import log,pi
from itertools import product
seed=[[27256,50355,-52553,-42389,37171,9022,15831,21075,2206],[-45722,50161,-34759,53893,-22173,4018,-22211,14138,8930]]
target=(.4478144847856634,-.0365938755304527,.3282607574303643)
vec=((1,0),(0,1),(sqrt(.5),sqrt(.5)),(sqrt(.5),1j*sqrt(.5)),(0,0))

def strip(v):
    x,y=ortho(v[:N],v[N:2*N])
    z=v[2*N:3*N]
    a,b=prod_r(z,x),prod_r(z,y)
    z=[f-a*g-b*h for f,g,h in zip(z,x,y)]
    c=sqrt(prod_r(z,z))
    if c<1e-7: raise ValueError
    return x,y,[f/c for f in z],v[-1]

def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def eval3(v,mode=(3,3),detail=False):
    try: x,y,z,t=strip(v)
    except ValueError: return -1.
    if t<=0.01 or t>.8: return -1.
    B,H=[sum((j+1)**2*f*f for row in rows for j,f in enumerate(row))*pi**2 for rows in ((x,y),(z,))]
    mass=2*log(5)-log(1-t)
    cost=mass+(5/(112*pi))**2*(2.4*B+t*(1+2.5*t)*H-mass**3/4)
    if cost>4.3 and not detail: return 0.
    g=[[sqrt(a)*u for u in row] for a,row in zip((.8,.8,t),(x,y,z))]
    ag=[[prod_r(r,u) for r in A] for u in g]
    b,c,d,e,f,h=(prod_r(g[i],ag[j]) for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)))
    l=[tuple(prod_r(r,u) for r in ps) for u in g]
    def probs(ab):
        i,j,k=(a*ab[0]+b*ab[1] for a,b in l)
        X,Y,Z=b+abs(i)**2,c+abs(j)**2,d+abs(k)**2
        P,Q,S=e+i*j.conjugate(),f+i*k.conjugate(),h+j*k.conjugate()
        F,G=(X+Y)/2-P.imag,(X+Y)/2+P.imag
        J=X*Y-abs(P)**2
        M=F*Z-.5*abs(Q-1j*S)**2
        K=G*Z-.5*abs(Q+1j*S)**2
        W=Z*J-X*abs(S)**2-Y*abs(Q)**2+2*(P*S*Q.conjugate()).real
        return (W,J-W,M-W,F-J-M+W,K-W,G-J-K+W,Z-K-M+W,1-X-Y-Z+J+K+M-W)
    data=[probs(ab) for ab in vec]
    def group(w):
        return [(w[i] if k&1 else 0)+(w[i+1] if k&2 else 0) for k,i in zip([mode[0],mode[1],mode[1]],[0,2,4])]+[w[6]]
    rowdata=[group(w) for w in data]
    def aff(a,b,c,d,o):
        m=(a+b)/2
        return m,c-m,(a-b)/2,d-m,o
    rows=[aff(*w) for w in zip(*rowdata)]
    a,b1,b2,c=rows
    dy=b1[3]-b2[3]
    b=tuple(i+j for i,j in zip(b1,b2))
    cof=[cross(b,c),cross(c,a),cross(a,b)]
    det=prod_r(a,cof[0])
    if abs(det)<1.e-13 or abs(dy)<1.e-12: return 0.
    radii=[]; lim=[]; coef=[]
    for i,u in enumerate(cof):
        w,m,n=[k/det for k in u]
        o=0 if i!=1 else 1/dy
        r=w/sqrt(o*o+m*m+n*n)
        cap=m*target[1]+n*target[2]
        radii.append(r)
        lim.append((1-w*target[0])/cap if cap>0 else 1.)
        coef.append((w,m,n,o))
    score=min(radii+lim)-1.5*max(0,cost-3.998)
    if detail:
        return score,cost,B,H,radii,lim,coef,rows,data,(x,y,z,t)
    return score

def problem(vec):
    _,cost,_,_,rads,_,coef,rows,data,_=eval3(vec,(3,2),True)
    def ef(i):
        u,v,x,y,off=[d[i] for d in data]
        a=.5*(u+v)
        return a,x-a,.5*(u-v),y-a,off
    F,A,B,C,G=[ef(i) for i in (0,1,2,3,6)]
    C=[2*z for z in C];B=[2*z for z in B]
    inv=[cross(C,G),cross(G,F),cross(F,C)]
    det=prod_r(inv[0],F)
    inv=[[y/det for y in x] for x in inv]
    ai=[prod_r(x,A) for x in inv]
    bi=[prod_r(x,B) for x in inv]
    form=[[a,.133*b,.133*c] for a,b,c in inv]
    return cost,form,ai,bi,F,A,B,C,G
def hinge(k):
    i,j,l=k
    a,b=.9482880979825124,.0589092347300554
    c,d=.1848839308339187,-.2672441661696326
    w=(a*a+c*c)*(i+l)+2*(a*b+c*d)*j+(b*b+d*d)*(i-l)
    disc=sqrt(max(0.,w*w-4*(a*d-b*c)**2*(i*i-j*j-l*l)))
    if disc<=abs(w):return .4*max(0.,w)
    return .1*(w+disc)**2/disc
def cut(f,g,l,u,r):
    M=[x/u for x in f]; N=[x/r for x in g]
    return hinge(M)-hinge([a-b for a,b in zip(M,N)])+hinge([-x for x in N]),hinge([x/l for x in g])
def loss(vec,mode,eps,show=False):
    from math import exp
    try:
        price,(f,c,g),(a,b,l),(u,w,r),F0,A0,B0,C0,G0=problem(vec)
        t=B0[3]/C0[3]
        if min(a,b,-l,u,w,r,t,C0[3])<1e-6: return 100.
        def mn(m,y=0):
            return m[0]-sqrt(prod_r(m[1:],m[1:])+y*y)
        def sub(x,y,z):
            return [s-t*z for s,t in zip(x,y)]
        m,n,k=[prod_r(x,target) for x in [f,c,g]]
        q0=prod_r((m,n,k),[F0[-1],C0[-1],G0[-1]])
        da=A0[-1]-prod_r((a,b,l),[F0[-1],C0[-1],G0[-1]])
        db=B0[-1]-prod_r((u,w,r),[F0[-1],C0[-1],G0[-1]])
        y=.133/C0[3]
        bmax,ap=cut(f,g,l,u,r)
        off=q0+db+ap*da
        margins=[mn(f),mn(sub(g,f,l/a)),mn(c,y),mn(sub(c,g,b/l),y),mn(sub(c,f,w/u)),t-w]
        vals=[.05*(.001-z) for z in margins]+[.03*(i-.997) for i in (m-u-ap*a,n-w-ap*b,k-r-ap*l)]+[.05*(1.02-bmax),.05*(ap-.6),0.,.1*(price-limit)]
        mx=max(vals)
        if show:
            print('eps %.8f price %.7f t %.7f min %.7f bmax %.7f ap %.7f off %.9f'%(eps,price,vec[-1],min(margins),bmax,ap,off))
            if eps<.000001:print((a,b,l),(u,w,r), 'margins',margins,'da,db',da,db,'gmin',mn(g),'M,N',m/u,k/r)
        return off+12*(mx+eps*log(sum(exp((i-mx)/eps) for i in vals)))
    except (ValueError,ZeroDivisionError,TypeError):
        return 100.

def optimize(w,mode,eps):
    def func(vec):
        return loss(vec,mode,eps)
    def grad(v):
        out=[]
        for i in range(len(v)):
            a,b=v[:],v[:]
            a[i]+=1.e-6
            b[i]-=1.e-6
            out.append((func(a)-func(b))/2.e-6)
        return out
    m=len(w)
    H=[[1.0*int(i==j) for j in range(m)] for i in range(m)]
    f=func(w)
    g=grad(w)
    for _ in range(150):
        p=[-prod_r(row,g) for row in H]
        a=1.
        slope=prod_r(g,p)
        while a>1.e-11:
            ww=[u+a*v for u,v in zip(w,p)]
            ff=func(ww)
            if ff<=f+.0001*a*slope: break
            a*=.5
        if a<=1.e-11 or f-ff<1.e-11: break
        gg=grad(ww)
        step=[a*v for v in p]
        dif=[r-q for r,q in zip(gg,g)]
        den=prod_r(step,dif)
        if den>1.e-15:
            v=[prod_r(row,dif) for row in H]
            c=1+prod_r(v,dif)/den
            for i in range(m):
                for j in range(m):
                    H[i][j]+=(c*step[i]*step[j]-step[i]*v[j]-v[i]*step[j])/den

        w,f,g=ww,ff,gg
    x,y,z,t=strip(w)
    return x+y+z+[t]

def best(start,mode,steps=(.0002,.00001,.0000004)):
    v=[i/1e6 for i in start]
    for eps in steps:
        v=optimize(v,mode,eps)
        loss(v,mode,eps,True)
    print('final',mode,[round(u*1e6) for u in v])
    return [round(u*1e6) for u in v]
start=[35173,291960,-769579,-548551,132912,-39969,26969,-9618,12092,-2610,7479,-593,5316,26,4053,213,3243,269,2743,304,2756,-307636,779994,-92483,467743,-172337,146972,-50232,89233,-20333,59408,-9373,41835,-4612,30709,-2229,23291,-773,18148,534,14496,3570,834762,442373,253480,-26991,106397,-101157,68639,-77558,39399,-57698,23890,-43347,15311,-33187,10174,-25934,6764,-20685,4040,-16869,-126,497556]
for limit in (3.999,4.014,4.022):
    start=best(start,(3,2))
