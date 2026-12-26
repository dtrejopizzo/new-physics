"""Dirichlet witness search and outward verification. Interval kernel and profile
polynomial adapted from the reviewed phase 004 certificate. No file inputs."""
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



N = 160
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


def dot(a,b):
    return sum(x.conjugate()*y for x,y in zip(a,b))


def orth(x,y):
    r = dot(x,x).real**0.5
    x = [a/r for a in x]
    t = dot(x,y)
    y = [b-t*a for a,b in zip(x,y)]
    r = dot(y,y).real**0.5
    return x,[b/r for b in y]


def fl(x):
    return (x.lo+x.hi)/(2*D)


def fz(z):
    return complex(fl(z.x),fl(z.y))


def search():
    # Objective: signed 10-word difference minus lambda times B.
    a,b = [[fz(x) for x in w] for w in modes]
    matA = [[fz(x) for x in row] for row in A]
    freq = list(map(fl,W))
    def mv(t):
        return [sum(x*y for x,y in zip(row,t)) for row in matA]
    def grad(x,y,lam):
        ax,ay = mv(x),mv(y)
        gx,gy = [0j]*N,[0j]*N
        prob = 0.
        for sign,h in [(1,a),(-1,b)]:
            r,t = dot(h,x),dot(h,y)
            kx = [u+r*v for u,v in zip(ax,h)]
            ky = [u+t*v for u,v in zip(ay,h)]
            xx,yy,xy = dot(x,kx).real,dot(y,ky).real,dot(x,ky)
            prob += sign*(.8*xx-.64*(xx*yy-abs(xy)**2))
            for i in indices:
                gx[i] += sign*((.8-.64*yy)*kx[i]+.64*xy.conjugate()*ky[i])
                gy[i] += sign*.64*(xy*kx[i]-xx*ky[i])
        cost = sum(w*(abs(u)**2+abs(v)**2) for w,u,v in zip(freq,x,y))
        gx = [g-lam*w*z for g,w,z in zip(gx,freq,x)]
        gy = [g-lam*w*z for g,w,z in zip(gy,freq,y)]
        xx,yy = dot(x,gx).real,dot(y,gy).real
        xy = (dot(x,gy)+dot(gx,y))*.5
        gx = [g-xx*u-xy.conjugate()*v for g,u,v in zip(gx,x,y)]
        gy = [g-xy*u-yy*v for g,u,v in zip(gy,x,y)]
        return prob-lam*cost,prob,cost,gx,gy
    alpha,zeta = orth([u+v for u,v in zip(a,b)],[-1j*(u-v) for u,v in zip(a,b)])
    x,y = orth([u+1j*v for u,v in zip(alpha,zeta)],[u-1j*v for u,v in zip(alpha,zeta)])
    out = []
    for lam in (0.,1e-6,2e-6,3e-6,4e-6,5e-6,8e-6,1e-5,1.5e-5,2e-5):
        state = grad(x,y,lam)
        step = 3.
        for loop in range(80):
            val,prob,cost,gx,gy = state
            dx = [g/(1+5*lam*w) for g,w in zip(gx,freq)]
            dy = [g/(1+5*lam*w) for g,w in zip(gy,freq)]
            trial = orth([u+step*v for u,v in zip(x,dx)],[u+step*v for u,v in zip(y,dy)])
            prop = grad(*trial,lam)
            if prop[0] > val:
                state = prop
                x,y = trial
                step = min(10.,step*1.15)
            else:
                step *= .5
        val,prob,cost,gx,gy = state
        resid = (dot(gx,gx).real+dot(gy,gy).real)**.5
        print('search',lam,'p %.7f B %.4f grad %.2e'%((1+prob)/2,cost,resid))
        out.append((lam,x,y,(1+prob)/2,cost))
    return out

def inner(a,b):
    return sum(x.star()*y for x,y in zip(a,b))


def exact(x,y):
    unit = 10**9
    def raw(v):
        return [Z(I(round(z.real*unit)),I(round(z.imag*unit)))/unit for z in v]
    x,y = raw(x),raw(y)
    a = inner(x,x).real().sqrt()
    x = [z/a for z in x]
    b = inner(x,y)
    y = [u-v*b for u,v in zip(y,x)]
    c = inner(y,y).real().sqrt()
    y = [z/c for z in y]
    g = [x,y]
    for i in R:
        for j in R:
            diff = inner(g[i],g[j])-int(i==j)
            check(diff.norm().hi < D//10**30, 'Gram error')
    return g


def tight(x):
    check(x.hi-x.lo < D//10**12,'insufficient precision')
    return x


def certify(g):
    col = [[sum(q*v for q,v in zip(row,z)) for row in A] for z in g]
    a = mat(lambda i,j: inner(g[i],col[j]))
    words = []
    for h in modes:
        t = [inner(z,h) for z in g]
        l = mat(lambda i,j: (a[i][j]+t[i]*t[j].star())*ETA)
        d = det(l)
        x,y = l[0][0].real(),l[1][1].real()
        v = [d,x-d,y-d,1-x-y+d]
        check(all(0<=tight(p).lo<=p.hi<=D for p in v),'probability')
        check(sum(v).lo<=D<=sum(v).hi,'sum')
        words.append(v)
    diff = [u-v for u,v in zip(*words)]
    check(diff[1].lo>0 and all(diff[i].hi<0 for i in (0,2,3)), 'decoder')
    p = tight((1+diff[1])/2)
    B = tight(sum(sum(w*q.norm() for w,q in zip(W,z)) for z in g))
    print('p',p,'B',B)
    for label,word in zip('+-',words):
        print(label,*word)
    return p,B


def comparator():
    # Optimize the readout on the cheapest plane by diagonalizing the difference.
    def small(h):
        return mat(lambda i,j: (A[i][j]+h[i]*h[j].star())*ETA)
    L,M = map(small,modes)
    d = det(L)-det(M)
    a,b = [(L[i][i]-M[i][i]).real() for i in R]
    disc = ((a-b)*(a-b)+4*(L[0][1]-M[0][1]).norm()).sqrt()
    t,u = (a+b+disc)/2,(disc-a-b)/2
    choices = [t,u,t-d,u+d]
    p = (I(max(r.lo for r in choices),max(r.hi for r in choices))+1)/2
    print('cheapest B plane',tight(p),'cost',5*PI*PI)


A = sea()
b1,b3 = map(signal,(1,3))
modes = [[(a+z*Z(0,sg))/SQ for a,z in zip(b1,b3)] for sg in (1,-1)]
comparator()
results = search()
for target in (.664868861680539,.666801537024585,.6675):
    ok = [row for row in results if row[3]>target]
    if ok:
        lam,x,y,_,_ = min(ok,key=lambda row:row[4])
        print('target',target,'lambda',lam)
        for label,column in zip('xy',(x,y)):
            print(label,[[round(z.real*10**9),round(z.imag*10**9)] for z in column])
        p,B = certify(exact(x,y))
        check(p.lo>round(target*10**15)*(D//10**15),'crossing')
    else:
        print('unreached',target)
