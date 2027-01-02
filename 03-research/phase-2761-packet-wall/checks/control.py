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


def weights(c, sign):
    log = ln((c+sign)/c)
    base = [I(1)]
    for k in range(1,141):
        base.append(-base[-1]*log/k)
    bound = I(1)/(c+min(sign,0))
    one = raw_form([v*log*sign/(k+1) for k,v in enumerate(base)],bound)
    two = raw_form([v/(c*(c+sign)) for v in base], bound*bound)
    return form(one,GS), form(two,GS)

def solve4(hl, hr, tl, tr):
    pairs = [(i,j) for i in R for j in R]
    rows = [[hl[i][k]*tl[l][j]+hr[i][k]*tr[l][j] for k,l in pairs]+[E[i][j]] for i,j in pairs]
    for j in range(4):
        pivot = rows[j][j]
        check(pivot.real().lo > 0, 'pivot')
        rows[j] = [z/pivot for z in rows[j]]
        for i in range(4):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return mat(lambda i,j: rows[2*i+j][4])


def graph(a, n, m, z):
    check(min((a-1).lo,n.lo,m.lo,(n*m-z.norm()).lo)>=0 and a.lo>D, 'trial')
    x, y = a+n, a-1+m
    delta = ((x+y)*(x+y)-4*z.norm()).sqrt()
    p, q = (delta-x+y)/(2*ETA), (delta+x-y)/(2*ETA)
    check(p.lo>0 and q.lo>D, 'poles')
    def residue(lam):
        numer = [[Z(y+ETA*lam),-z],[-z.star(),Z(x-ETA*lam)]]
        return mat(lambda i,j: numer[i][j]/(ETA*delta))
    tl, tr = residue(-p), residue(q)
    hl, ll = weights(p,1)
    hr, rr = weights(q,-1)
    lr = mat(lambda i,j: (hl[i][j]+hr[i][j])/(p+q))
    w = solve4(hl,hr,tl,tr)
    l, r = times(w,tl), times(w,tr)
    return p,q,times(GS,l),times(GS,r)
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
    def fixed(a):return I(int(Fr(a)*D),int(Fr(a)*D))
    start=(*map(fixed,('1.1159803384326351418','.2507723971306807285','.0428920904025266083')),Z(fixed('-.0534703497362226624'),fixed('-.0106206059459595701')))
    p,q,l,r=graph(*start)
    from decimal import Decimal as Dec,getcontext
    getcontext().prec=60
    def mid(x):
        check(x.hi-x.lo<D//10**23,'input width')
        return Dec(x.lo)/D
    pi=mid(PI)
    phases=[-(1+1/mid(p)).ln()/(2*pi),-(1-1/mid(q)).ln()/(2*pi)]
    weights=[[(mid(a[i][j].x),mid(a[i][j].y)) for i in R] for a,j in [(l,1),(r,0)]]
    print('shifts',*(str(x)[:18] for x in phases))
    check(max(map(abs,phases))<Dec('.3') and all(sum(abs(a)+abs(b) for a,b in row)<4 for row in weights),'scale')
    def trig(x):
        x-=2*pi*int(x/(2*pi))
        c=s=t=Dec(1)
        for j in range(1,41):
            t=-t*x*x/(2*j*(2*j-1));c+=t;s+=t/(2*j+1)
        return c,x*s
    def sinc(x):
        a=pi*x
        assert abs(a)>Dec('.0001')
        return trig(a)[1]/a
    def ch(x):
        t=x.exp();return (t+1/t)/2
    def b(i):
        x=Dec(i)/16;y=1-2/(1+x.exp())
        u,v=trig(-pi*y*21/20)
        def packet(j):
            z=(sinc(y+j)+sinc(y-j))/(16*ch(x/2))
            return z*u,z*v
        return [packet(Dec('.5')),packet(Dec('1.5'))]
    def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def scale(a):return tuple(int(z*10**30) for z in a)
    B=[b(i) for i in range(-1600,1601)]
    samples=[]
    for coeff,freq in zip([[(1,0),(0,0)],[(0,0),(1,0)]]+weights,[Dec(0)]*2+phases):
        def rotated(i):
            x=Dec(i)/16
            return scale(tuple(z/(2*pi*ch(x/2)) for z in trig(x*freq)))
        K=[rotated(i) for i in range(-3200,3201)]
        A=[scale(tuple(x+y for x,y in zip(mul(row[0],coeff[0]),mul(row[1],coeff[1])))) for row in B]
        def conv(j):
            x=y=0
            for i,(a,b0) in enumerate(A):
                c,d=K[4800+4*j-i]
                x+=a*c-b0*d;y+=a*d+b0*c
            return Dec(x)/10**60,Dec(y)/10**60
        samples.extend(zip(*(conv(j) for j in range(-400,401))))
    transforms='[[4.822255, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 4.052709, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [-1.101207, 0.0, 1.829008, 0.0, 0.0, 0.0, 0.0, 0.0], [-0.0, -16.299933, 0.0, 96.70485, 0.0, 0.0, 0.0, 0.0], [-4.42026, 15.022283, 0.093807, -89.450197, 14.87325, 0.0, 0.0, 0.0], [5.204755, -5.704583, 13.226669, -2.278591, -4.761456, 25.593478, 0.0, 0.0], [-12.456699, 31.024485, -10.293454, 106.240025, -78.666893, -16.72003, 45.815019, 0.0], [22.667209, -93.074893, -187.886313, 81.789215, -31.465867, 73.046064, 23.614174, 97.111549]]'
    import json
    G=[]
    for co in json.loads(transforms,parse_float=Dec):
        assert sum(map(abs,co))<620
        v=[sum(x*y for x,y in zip(co,row)) for row in zip(*samples)]
        G.append(v)
        d2=sum((x-2*y+z)**2 for x,y,z in zip(v,v[1:],v[2:]))*64
        print('D2 squared',str(d2)[:9])
        assert d2<4
    mesh=Dec('.25')
    def kernel(x):
        if not x:return 1/pi**2
        z=(x/2).exp()
        return x/(pi*pi*(z-1/z))
    T=[kernel(i*mesh) for i in range(257)]
    S=10**18
    def wall(a,b):
        a,b=Dec(a),Dec(b)
        assert b*(ch(Dec(32))-1)>10**6
        M=[]
        for i in range(-128,129):
            row=[]
            for j in range(-128,i+1):
                v=-T[i-j]+sum(g[i+400]*g[j+400] for g in G)
                if i==j:
                    cost=a-Dec('.010')+b*(ch(mesh*max(0,abs(i)-1))-1)
                    v+=cost/mesh-Dec('1e-6')
                row.append(int(S*v))
            M.append(row)
        for k in range(len(M)):
            pivot=M[k][k]
            if pivot<=0:raise ArithmeticError((a,b,k))
            for i in range(k+1,len(M)):
                row=M[i];z=row[k]
                for j in range(k+1,i+1):row[j]-=z*M[j][k]//pivot
                row[i]-=len(M)
        print('certified',a,b,a+9870*b)
    wall('.063','.000004')
    assert max(abs(x) for g in G for x in g)<2
    H=Dec('.8')*(Dec('.059352')*Dec('.10248')).sqrt()
    assert (Dec('.431555')+Dec('.6')*Dec('.08')**2+Dec('.16')*H)/Dec('1.0064')<Dec('.442546')
def lower(p):
    n=100000;m=(n+1)*p//1000000
    mass=[0]*(n+1);total=0
    for step in [-1,1]:
        a=b=10**32
        for i in range(m,n+1 if step==1 else -1,step):
            if i!=m or step==1:mass[i]=a;total+=b
            if step==1:num,den=(n-i)*p,(i+1)*(1000000-p)
            else:num,den=i*(1000000-p),(n-i+1)*p
            a=a*num//den;b=(b*num+den-1)//den
    return [v*10**20//total for v in mass]
overlap=sum(map(min,lower(437489),lower(442546)))
print('testing overlap lower in 1e-20 units',overlap)
assert overlap>10**19
