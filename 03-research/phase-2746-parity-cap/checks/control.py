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
    SA = form(raw_form([I(1)/2,I(1)/2],I(1)),GS)
    A0 = (SA[0][0].real()+SA[1][1].real())/2
    print('d',DIST,'mean sea',A0)
    T=form(raw_form([I(1)/3,I(1)/2,I(1)/6],I(1)),GS)
    H=times(SA,SA)
    for i in R:
        for j in R:print((T[i][j]-H[i][j]).real())
    trace=sum((T[i][i]-H[i][i]).real() for i in R)
    check(trace.hi*100000<9394*D,'cross trace')
    check(2*256*9394<694**2*10 and 256*9394<491**2*10,'real and complex bounds')
# outward grid, tan half angles
U=10**6
from math import isqrt
def up(n):return isqrt(n)+1
def sc(i):
    return (2*i*U*U//(i*i+U*U),(U*U-i*i)*U//(i*i+U*U))
def bound(box):
    s=[];c=[];sl=[];cl=[]
    for l,h in box:
        a,b=sc(l);e,f=sc(h)
        s.append(e+1);c.append(b+1);sl.append(a);cl.append(f)
    x=[s[i]*c[(i+1)%4]*c[(i+2)%4]*c[(i+3)%4] for i in range(4)]
    y=s[0]*s[1]*c[2]*c[3]+s[2]*s[3]*c[0]*c[1]
    z=min(sl[2]*cl[1],2*max(0,sl[2]*cl[1]-s[1]*c[2]))*sl[3]*cl[0]//2
    # sup mixed minus z/2 times last two squares
    A=up(x[0]**2+x[1]**2);B=up(x[2]**2+x[3]**2)
    # tangent -z t²/2 <= z h²/2 - z h t
    h=min(694,B*1000//max(1,z),694*B//max(1,up(A*A+B*B)))
    def solo(t):
        k=min(491,1000*t//max(z,1))
        return z*k*k+982*(1000*t-z*k)
    return y+min(982000*(x[0]+x[1])+solo(x[2])+solo(x[3]),(z*h*h+1388*up((1000*A)**2+(1000*B-z*h)**2)))//2000000+1
todo=[[(0,U)]*4];n=0
while todo:
    box=todo.pop();n+=1
    if bound(box)*1000<1115*U**4:continue
    w,i=max((b-a,i) for i,(a,b) in enumerate(box))
    if w<10:raise ValueError(box)
    a,b=box[i];m=(a+b)//2
    for l,h in [(a,m),(m,b)]:
        todo.append([(max(p,l) if j>=i else p,min(q,h) if j<=i else q) for j,(p,q) in enumerate(box)])
print(n)
