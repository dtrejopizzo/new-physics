"""Global two-gate enclosure by the interval spectral representation. No imports from the project."""
from fractions import Fraction as Fr
from math import comb, factorial, isqrt

D = 10**105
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
    for i in reversed(range(187)):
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
    return sum(I((-1)**k)/((2*k+1)*n**(2*k+1)) for k in range(85)) + I(-1, 1)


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


def tables():
    # Spectral polynomials in z^k/k!, products and contracted generating functions.
    pol = [[I(1)]+[I(0)]*70]
    for n in range(70):
        pol.append([(-(k*pol[n][k-1]/PI if k else I(0))
                     -(n*pol[n-1][k] if n else I(0)))/(n+1) for k in range(71)])
    raw = [[sum(c[n]*pol[n][k] for n in range(k,71)) for k in range(71)]
           for c in map(coefficients,(1,3))]
    sinc = [I(1)]
    for k in range(1,71):
        sinc.append(-sinc[-1]*PI*PI/(2*k*(2*k+1)))
    mgf = [I(1), I(0)]
    for k in range(2,141):
        mgf.append(-sum(sinc[j]*mgf[k-2*j] for j in range(1,k//2+1)))
    def contract(i, j):
        ab = [sum(raw[i][r]*raw[j][k-r]*comb(k,r)
                  for r in range(max(0,k-70),min(70,k)+1)) for k in range(141)]
        return [sum(ab[r]*mgf[r-k] for r in range(k,141)) for k in range(141)]
    return [contract(i,j) for i,j in ((0,0),(0,1),(1,1))]


def raw_form(coeff, bound):
    pad = I(-3,3)*bound/10**30
    v = [sum(x*y for x,y in zip(row,coeff))+pad for row in TABLE]
    return mat(lambda i,j: Z(v[i+j]))
if __name__ == '__main__':
    TABLE = tables()
    GRAM = raw_form([I(1)],I(1))
    R1 = GRAM[0][0].real().sqrt()
    T1 = GRAM[0][1].real()/R1
    R3 = (GRAM[1][1].real()-T1*T1).sqrt()
    GS = [[Z(1)/R1,Z(-T1)/(R1*R3)],[Z(0),Z(1)/R3]]
    DIST = R1*R3
    check(37799548647428*D < DIST.lo*10**14 <= DIST.hi*10**14 < 37799548647429*D,'old enclosure')
    # full moments polynomial beta via integration by parts
    # E[λ(1-λ) f' + (1+t-2λ) f]=0
    # x=1-1.6λ, (1-x)(x+.6)=.6+.4x-x²
    # (2+n) F[n+1]=(.4(n+1)-1.6t)F[n]+.6n F[n-1]
    co=[I(1)];old=[]
    M=[]
    for n in range(78):
        m=form(raw_form(co,I(1)),GS)
        M.append([[m[i][j].real() for j in R] for i in R])
        v=co+[I(0)];u=[I(0)]+co;o=old+[I(0),I(0)]
        old,co=co,[(2*(n+1)*v[k]-8*u[k]+3*n*o[k])/(5*(n+2)) for k in range(n+2)]
    S=[]
    for n in range(76):
        S.append([[M[n+2][i][j]-sum(M[1][i][k]*M[n+1][k][j] for k in R)-sum(S[l][i][k]*M[n-l][k][j] for l in range(n) for k in R) for j in R] for i in R])
    T=[s[0][0]+s[1][1] for s in S]
    r=I(816)/1000
    check(12500000 < 102*123196,"ratio cover")
    powers=[I(1)]
    for k in range(76):powers.append(powers[-1]*r)
    tail=I(241)/1000*powers[76]*comb(78,2)/(1-r*79/77)
    from functools import lru_cache
    @lru_cache(None)
    def terms(i):
        p=I(i)/125
        seq=[I(1)]
        for n in range(1,76):seq.append(-seq[-1]*p)
        return [v*(n+1) for n,v in enumerate(seq)]
    @lru_cache(None)
    def g(i,j):
        p=I(i)/125
        q=I(j)/125
        c=I(0)
        v=w=I(0)
        for n,z in enumerate(terms(i)):
            c=q*c+z
            v=v+c*T[n]
            w=w+c*T[n]*(-1)**n
        return Fr((2*p*p*(I(max(v.hi,w.hi),max(v.hi,w.hi))+tail)).hi,D)
    f=Fr(111598,100000)
    @lru_cache(None)
    def volume(j):
        # Dominate absolute odd moments by geometric mean of adjacent even ones.
        q=I(j)/125
        u=I(0)
        for n in range(74):
            b=T[n] if not n%2 else (T[n-1]*T[n+1]).sqrt()
            u=u+terms(j)[n]*b*(-1)**n
        u=q*q*(u+I(241)/1000*powers[74]*75/(1-r*76/75))
        return 1-2*Fr(u.hi,D)
    @lru_cache(None)
    def detlower(i):
        p=I(i)/125
        x=sum(terms(i)[n]*T[n] for n in range(76))
        y=sum(terms(i)[n]*T[n]*(-1)**n for n in range(76))
        return 1+max(0,Fr((p*p*(I(min(x.lo,y.lo),min(x.lo,y.lo))-tail)).lo,D))
    def h(i):return Fr(i,125)
    def low(i):return 2*f*h(i-1)/(1+h(i-1))
    def row(i,j):
        p=h(i-1);q=h(j)
        def bound(k,l):
            v=max(g(k,j),g(k,j-1))
            return min(2*(1-l)/(1-q),v/(1+v*(1-q)/2))
        x=(1+q)*bound(-i,low(j))
        y=(1+max(0,q-p)*q/(p+q+2*p*q))*bound(i,low(j))
        z=bound(j,low(i))
        return x,y,z
    def killed(i,j):
        x,y,z=row(i,j)
        a,b,c=row(j,i)
        assert y+z<1 and b+c<1
        A=x/(1-z)+a/(1-c)
        B=y/(1-z)+b/(1-c)
        def root(t):return Fr(isqrt(int(t*10**20))+1,10**10)
        C=root(x*y)/(1-z)+root(a*b)/(1-c)
        return A<2 and (2-A)*(2-B)>C*C
    def test(i,j):
        if low(j)**2*detlower(i-1)>1 or low(i)**2*detlower(j-1)>1:return 0
        ratio=h(i)*(1+h(j))/(h(j)*(1+h(i)))
        def loss(k,l):
            v=g(k,0)/2
            return min(1-l,v/(1+v))
        separate=1-2*(loss(i,low(j))+loss(j,low(i)))
        if ratio**2<max(volume(j),separate)*detlower(i-1)**2:return 1
        if killed(i,j):return 2
        return 3
    groups=[[] for _ in range(4)]
    for j in range(1,103):
        for i in range(1,j+1):groups[test(i,j)].append((i,j))
    for a in groups:
        print(len(a), min(a,default=None), max(a,default=None))
    print('q indices',min(j for i,j in groups[3]),max(j for i,j in groups[3]))
    check(list(map(len,groups))==[324,3775,319,835],'ordered cover')
    check(all(42<=i<=93 and 70<=j<=100 for i,j in groups[3]),'residual')
    for j in sorted(set(j for i,j in groups[3])):
        print(j,*(i for i,k in groups[3] if k==j))
