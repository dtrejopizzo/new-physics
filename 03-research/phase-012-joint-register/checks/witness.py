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



N = 32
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




SELECTED=[[539523,5693937,-6960345,-1990696,156195,1364924,-242462,1479026,-154480,1404670,-40138,1296214,59430,1184508,141719,1076957,209781,974477,266930,875693,315836,778018,358427,677553,395832,567932,427930,436641,451324,250138,448073,-188093],[-4408232,308805,-593055,5787641,-5401925,1088949,-2721720,841375,-1696393,740933,-1112052,662354,-726776,589607,-450613,519409,-240686,450260,-73419,380616,65529,308373,185666,230361,293878,141262,395674,30689,495760,-127492,595995,-460066]]
PAIR=[[(a,0) if i%2==0 else (0,a) for i,a in enumerate(row)] for row in SELECTED]

def inner(x,y):
    return sum(a.star()*b for a,b in zip(x,y))


def orth():
    x,y = [[Z(a,b)/10**7 for a,b in v] for v in PAIR]
    r = inner(x,x).real().sqrt()
    x = [z/r for z in x]
    t = inner(x,y)
    y = [a-b*t for a,b in zip(y,x)]
    r = inner(y,y).real().sqrt()
    g = [x,[z/r for z in y]]
    for i in R:
        for j in R:
            check((inner(g[i],g[j])-int(i==j)).norm().hi < D//10**30,'Gram')
    return g


def bloch(a):
    x,y = (a[i][i].real() for i in R)
    check((a[0][1]-a[1][0].star()).norm().hi < D//10**30,'Hermitian')
    return [(x+y)/2,a[0][1].x,-a[0][1].y,(x-y)/2]


def lin(x,y,c=1):
    return [a+c*b for a,b in zip(x,y)]


def scale(x,c):
    return [a*c for a in x]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def unit(x):
    return scale(x,I(1)/dot(x,x).sqrt())


def cross(x,y):
    return [x[j]*y[k]-x[k]*y[j] for j,k in ((1,2),(2,0),(0,1))]


def outer(a,b):
    return [scale(b,x) for x in a]


def plus(*a):
    return [[sum(c) for c in zip(*rows)] for rows in zip(*a)]


def factor(m,r):
    return [scale(x,r) for x in m]


def mv(a,x):
    return [dot(r,x) for r in a]


def trans(a):
    return list(zip(*a))


def prod(a,b):
    return [mv(trans(b),r) for r in a]



ID3 = [[I(int(i==j)) for j in range(3)] for i in range(3)]
sigma = [[[Z(0),Z(1)],[Z(1),Z(0)]],
         [[Z(0),Z(0,-1)],[Z(0,1),Z(0)]],
         [[Z(1),Z(0)],[Z(0),Z(-1)]]]
A = sea()
modes = [signal(1),signal(3)]
g = orth()
col = [[sum(q*v for q,v in zip(row,z)) for row in A] for z in g]
a = mat(lambda i,j:inner(g[i],col[j]))
t = mat(lambda i,j:inner(g[i],modes[j]))
h = times(t,adj(t))
check(det(h).lo>0,'signal rank')
tr = (a[0][0]+a[1][1]).real()
cof = mat(lambda i,j: ID[i][j]*tr-a[i][j])
both = scale(lin([det(a),I(0),I(0),I(0)],bloch(form(cof,t))),ETA*ETA)
total = scale(lin([tr,I(0),I(0),I(0)],bloch(times(adj(t),t))),ETA)
one = lin(total,both,-2)
none = lin(lin([I(1),I(0),I(0),I(0)],total,-1),both)
Y = trans([scale(lin([sum(times(s,a)[i][i] for i in R).real(),I(0),I(0),I(0)],
                     bloch(form(s,t))),ETA) for s in sigma])

z = unit(cross(both[1:],none[1:]))
kt = trans(Y[1:])
normal = mv(kt,z)
e1 = cross(none[1:],z)
e2 = cross(z,both[1:])
div = dot(e1,both[1:])
def center(i):
    return scale(lin(scale(e1,int(i==0)-both[0]),scale(e2,int(i==3)-none[0])),I(1)/div)
def length(u):
    return dot(u,u).sqrt()
centers = [center(i) for i in range(4)]
lengths = [length(v) for v in centers]
contrast = [lin(Y[0],mv(kt,v)) for v in centers]

def ab(x):
    return I(max(0,x.lo,-x.hi),max(x.hi,-x.lo))

def mx(xs):
    return I(max(x.lo for x in xs),max(x.hi for x in xs))

def sq(x):
    return x*x

def report(tag,n):
    print(tag,'axis',*n)
    y = mv(Y,n)
    rows = [both,scale(lin(one,y),I(1)/2),scale(lin(one,y,-1),I(1)/2),none]
    s = dot(normal,n)
    check(ab(s).lo>0,'missing coordinate')
    dy = [I(0),I(1),I(-1),I(0)]
    v = []
    for i in range(4):
        delta = (dy[i]-dot(contrast[i],n))*(1 if s.lo>0 else -1)/ab(s)
        r = lin(centers[i],z,delta)
        for j,row in enumerate(rows):
            check(ab(row[0]+dot(row[1:],r)-int(i==j)).hi*10**18 < D,'inverse')
        v.append(I(1)/length(r))
    p = (1+sum(ab(row[2]) for row in rows))/2
    print('facet radii',*v)
    print('sign',p,'visibility',-mx([-w for w in v]))
    return p,-mx([-w for w in v])


p,joint = report('J',ID3[1])
check(joint.lo*10**6 > 115554*D,'visibility')
check(ab(dot(normal,ID3[1])).lo>0,'normal')
y=mv(Y,ID3[1])
effects=[both,scale(lin(one,y),I(1)/2),scale(lin(one,y,-1),I(1)/2),none]
signal=dot(normal,ID3[1])
dual=[]
for i,row in enumerate(effects):
    s=(0,1,-1,0)[i]
    delta = (I(s)-dot(contrast[i],ID3[1]))*(1 if signal.lo>0 else -1)/ab(signal)
    r=lin(centers[i],z,delta)
    dual.append(r)
    print('word',('11','10','01','00')[i],*row)
    print('inverse',*r)
    print('sign pair',row[0]+row[2],row[0]-row[2])
print('minimum angle noise margin at 0.11',1-I(11)/100/joint)
check((1-I(11)/100/joint).lo>D//25,'decoder slack')
B=sum(W[i]*g[j][i].norm() for i in indices for j in R)
print('gate derivative price',B)
peak=SQ*sum(x.norm().sqrt() for row in g for x in row)
prime=SQ*sum(PI*(i+1)*x.norm().sqrt() for row in g for i,x in enumerate(row))
# use l2 for the two simultaneous channels and sum over Fourier indices
G=SQ*sum((g[0][i].norm()+g[1][i].norm()).sqrt() for i in indices)
Gprime=SQ*sum(PI*(i+1)*(g[0][i].norm()+g[1][i].norm()).sqrt() for i in indices)
b=2*G
db=2*Gprime+b*b*b/2
theta=I(5)/(112*PI)
rms=(2*ln(I(5))+4*B*theta*theta).sqrt()
print('drive RMS upper',rms,'crude peak',b,b+theta*db)
check(rms.hi<2*D,'budget')
print('PASS')
