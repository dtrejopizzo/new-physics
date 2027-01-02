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
from fractions import Fraction as F
from math import factorial as fac,comb
S=10**22
p=F('3.1415926535897932384626433832795028841971')
def coefficients(j):
    t=[F(int(10**35*(-1)**k*(p*j/2)**(2*k)/fac(2*k)),10**35) for k in range(85)]
    m=[sum(a*F(2,2*k+i+1) for k,a in enumerate(t)) if i%2==0 else 0 for i in range(71)]
    m=[F(int(x*10**30),10**30) for x in m]
    return [int(S*p**n/fac(n)*sum(comb(n,i)*F(21,20)**(n-i)*m[i] for i in range(n+1))) for n in range(71)]
U,V,W=map(coefficients,(1,3,9))
co=[[I(7*x+24*y)/(25*S) for x,y in zip(U,W)],[I(x)/S for x in V]]
def tables():
    # Spectral polynomials in z^k/k!, products and contracted generating functions.
    pol = [[I(1)]+[I(0)]*70]
    for n in range(70):
        pol.append([(-(k*pol[n][k-1]/PI if k else I(0))
                     -(n*pol[n-1][k] if n else I(0)))/(n+1) for k in range(71)])
    raw = [[sum(c[n]*pol[n][k] for n in range(k,71)) for k in range(71)]
           for c in co]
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
tab=tables()
pad=I(-1,1)*10**87
mom=[]
for k in range(18):
    if not k:
        vals=[I(int(j!=1))-v[0]+pad for j,v in enumerate(tab)]
    else:
        poly=[I(1),I(1)]
        for j in range(1,k):
            poly=[x-y/j for x,y in zip(poly+[I(0)],[I(0)]+poly)]
        vals=[sum(x*y for x,y in zip(poly,v))/(k*(k+1))+pad for v in tab]
    mom.append(vals)
for k in (0,1):print(k,*mom[k])
def value(t):
    a,b,c=[I(0)]*3
    power=I(1)
    for u,v,w in mom:
        a,b,c=a+power*u,b+power*v,c+power*w
        power=power*(1-t)
    err=I(-1,1)*10**89
    a,b,c=a+err,b+err,c+err
    d=(a+c)/2
    cross=((a-c)/2)*((a-c)/2)+b*b
    S=d+cross/(1-d)
    obj=t+I(1)/S
    return obj,obj*obj/(t*4),I(1)/S+cross/((1-d)*(1-d)*S*S)
assert F(1,8)**18*F(8,7)<F(1,10**16)
assert F(8*7**71,fac(71))+4*3**7*(F(15**170,fac(170))+F(85,10**35)+F(5,10**39))+F(2*3**7,10**30)+F(71,10**22)+F(30*3**7,10**39)<F(1,10**19)
t=I(10756)/10000
U=value(t)
power=I(1)
a=b=c=aa=bb=cc=I(0)
for j,(u,v,w) in enumerate(mom):
    a,b,c=a+power*u,b+power*v,c+power*w
    aa,bb,cc=aa+(j+1)*power*u,bb+(j+1)*power*v,cc+(j+1)*power*w
    power=power*(1-t)
pad=I(-1,1)*10**89
a,b,c,aa,bb,cc=[s+pad for s in (a,b,c,aa,bb,cc)]
d=(a+c)/2
cross=Z((a-c)/2,b)
alpha=cross/(1-d)
S=d+cross.norm()/(1-d)
gamma=alpha/S
norm=((aa+cc)/2*(1+alpha.norm())+((alpha.star()*Z((aa-cc)/2,bb)).x)*2)/(S*S)
A=1+(U[2]-norm)/(t-1)
B=U[0]-t*A
print('a,b,norm,gamma',A,B,norm,gamma)
assert F(19,1)*F(8,100)**18/(1-F(8,100))**2<F(1,10**16)
def box(x,y):return I(x*D//10**6,y*D//10**6)
gram=box(124354,124357)
off=Z(box(-25089,-25085),box(49965,49968))
assert norm.hi*1000<1365*D and (A-1).hi*10000<169*D
s2=(I(109)/1000)*(I(109)/1000)
for i in range(168):
    p=(1+box(i*1000,(i+1)*1000))/2
    q=1-p
    u,v=1-p/A,1-q/A
    def col(u,x):
        return gram*(u*u+x.norm())+2*u*(off*x).x
    tr=col(u,gamma*q/B)+col(v,gamma*p/B)
    det=u*v-p*q*gamma.norm()/(B*B)
    assert tr.lo>2*s2.hi
    assert (I(12338)/10**6*det*det-s2*tr+s2*s2).lo>0
    x,y=p/A-q/B,q/A-p/B
    assert ((x*x+y*y)*I(169)/10000).hi*10**6<961*D
l=F(65,10**7)
assert F(455,1000)**2<F(2079,10000)
assert (F(455*109,10**6)-F(31,1000)-6*l)**2>2*F(13,1000)**2
delta=F(18,10**6)
assert 2*l*F(1365,1000)<delta
assert F(117,100)**2>F(1365,1000)
assert delta*F(117,100)+2*l*F(117,100)<F(4,10**5)
base=1-F(D,(A*B).hi)+4*delta+delta**2
improved=base-(F(13,1000)-F(4,10**5))**2/F(1365,1000)
print('score ppb',int(base*10**9)+1,int(improved*10**9)+1)
target=F(48,100)**2*improved/(1-F(168,1000)**2)
pilot=F(32,100)**2*base/(1-F(752,1000)**2)
risk=1/(10**5*max(target,pilot)+(F(22,7)/F(35,100))**2)
print('risk lower ppb',int(risk*10**9))
assert improved<F(100474,10**6) and risk>F(40604,10**8)
