"""Finite joint witness. Reviewed interval sine core of 009 plane.py."""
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



N = 16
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
def val(x,y,raw=False):
    Ax,Ay=[[prod_r(row,v) for row in A] for v in (x,y)]
    a,b,c=.8*prod_r(Ax,x),.8*prod_r(Ay,y),.8*prod_r(Ax,y)
    u,v=[sqrt(.8)*prod_r(x,p) for p in ps]
    t,w=[sqrt(.8)*prod_r(y,p) for p in ps]
    d=abs(u*w-v*t)
    if d<1.e-6: return 0.
    total=[u*u+t*t,v*v+w*w,u*v+t*w]
    both=[b*u*u+a*t*t-2*c*u*t,b*v*v+a*w*w-2*c*v*w,b*u*v+a*t*w-c*(u*w+v*t)]
    def row(x,offset): return [offset+(x[0]+x[1])/2,x[2],(x[0]-x[1])/2]
    e,f,g=row(total,a+b)
    j,k,l=row(both,a*b-c*c)
    det=f*l-g*k
    if abs(det)<1.e-8: return 0.
    r=[]
    for i in range(3):
        m=((i-e)*l-g*(int(i==2)-j))/det
        n=((int(i==2)-j)*f-k*(i-e))/det
        r.append(m*m+n*n+(int(i==1)/d)**2)
    if raw: return r
    return 1/sqrt(max(r))
def search(x,y,sweeps):
    x,y=ortho(x,y)
    v=val(x,y)
    step=.24
    for l in range(sweeps):
        v0=v
        for i in range(2*N):
            for sign in [1,-1]:
                vec=x+y
                vec[i]+=sign*step
                s,t=ortho(vec[:N],vec[N:])
                score=val(s,t)
                if score>v:
                    v=score
                    x,y=s,t
                    break
        if v-v0 < 1.e-6*step: step*=.61
        if step<1.e-6: break
    return v,x,y
def price(pair): return sum((i+1)**2*t*t for x in pair for i,t in enumerate(x))*9.8696044011
trials=[]
for k in (1,2,3,4,5):
    x,y=ps[0][:],ps[1][:]
    x[k]+=.3
    y[k-1]+=.3
    v,x,y=search(x,y,115)
    print('screen',k,'radius %.5f'%v,'B %.4f'%price((x,y)))
    trials.append((v,x,y))
best,x,y=max(trials)
rounded=[[round(u*100000) for u in row] for row in (x,y)]
print('integers',rounded)

def refine(x,y):
    def loss(vec):
        a,b=ortho(vec[:N],vec[N:])
        return -val(a,b),vec
    base=x+y
    p=len(base)
    pts=[loss(base)]
    for i in range(p):
        v=base[:]
        v[i]+=.02
        pts.append(loss(v))
    for iteration in range(1500):
        pts.sort()
        if pts[-1][0]-pts[0][0] < 1.e-14:
            break
        centroid=[sum(row[1][i] for row in pts[:-1])/p for i in range(p)]
        def step(k):
            return loss([a+k*(a-b) for a,b in zip(centroid,pts[-1][1])])
        r=step(1)
        if r<pts[0]:
            pts[-1]=min(r,step(2))
        elif r<pts[-2]:
            pts[-1]=r
        else:
            z=step(.5 if r<pts[-1] else -.5)
            if z<min(pts[-1],r):
                pts[-1]=z
            else:
                pts=[pts[0]]+[loss([(a+b)/2 for a,b in zip(pts[0][1],v)]) for _,v in pts[1:]]
    best,raw=min(pts)
    a,b=ortho(raw[:N],raw[N:])
    return -best,a,b
for j in range(2):
    best,x,y=refine(x,y)
    print("refined %d radius %.7f B %.4f"%(j,best,price((x,y))))
rounded=[[round(u*100000) for u in row] for row in (x,y)]
print("refined integers",rounded)

def optimize(x,y,penalty):
    import math
    def func(v):
        X,Y=ortho(v[:N],v[N:])
        raw=val(X,Y,True)
        top=max(raw)
        return top+penalty*math.log(sum(math.exp((f-top)/penalty) for f in raw))
    def grad(v):
        out=[]
        for i in range(len(v)):
            a,b=v[:],v[:]
            a[i]+=1.e-6
            b[i]-=1.e-6
            out.append((func(a)-func(b))/2.e-6)
        return out
    w=x+y
    m=len(w)
    H=[[.001*int(i==j) for j in range(m)] for i in range(m)]
    f=func(w)
    g=grad(w)
    for _ in range(90):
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
    return ortho(w[:N],w[N:])

for penalty in (2.,.05,.0002):
    x,y=optimize(x,y,penalty)
    print("smooth",penalty,"radius %.7f B %.4f"%(val(x,y),price((x,y))))
rounded=[[round(u*10**7) for u in row] for row in (x,y)]
print('selected',rounded)

SEED = [[318438,6025435,-6848816,-1745143,432224,1678679,44997,1761174,190652,1638791,391098,1445946,618893,1142571,922594,164366],[-4654804,722547,-542433,6088743,-5303550,1229805,-2447623,939607,-1280457,784360,-533588,611491,75065,333045,734306,-600616]]
check(rounded==SEED,'16 trial')
N=32
indices=range(N)
phase=[Z(0,1) if i%2 else Z(1) for i in indices]
sea_mat=sea()
ps=[[to_f((p.star()*f).real()) for p,f in zip(phase,signal(j))] for j in (1,3)]
A=[[to_f((phase[i].star()*sea_mat[i][j]*phase[j]).real()) for j in indices] for i in indices]
x,y=ortho(*[[u*1.e-7 for u in y]+[0.]*(N-len(y)) for y in SEED])

def optimize(x,y,penalty):
    import math
    def func(v):
        X,Y=ortho(v[:N],v[N:])
        raw=val(X,Y,True)
        top=max(raw)
        return top+penalty*math.log(sum(math.exp((f-top)/penalty) for f in raw))
    def grad(v):
        out=[]
        for i in range(len(v)):
            a,b=v[:],v[:]
            a[i]+=1.e-6
            b[i]-=1.e-6
            out.append((func(a)-func(b))/2.e-6)
        return out
    w=x+y
    m=len(w)
    H=[[.001*int(i==j) for j in range(m)] for i in range(m)]
    f=func(w)
    g=grad(w)
    for _ in range(90):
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
    return ortho(w[:N],w[N:])

for penalty in (2.,.05,.0002):
    x,y=optimize(x,y,penalty)
    print("smooth",penalty,"radius %.7f B %.4f"%(val(x,y),price((x,y))))
rounded=[[round(u*10**7) for u in row] for row in (x,y)]
print('selected',rounded)
