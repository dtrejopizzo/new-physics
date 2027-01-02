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
    def pair(left,cross,right):
        aa,bb = form(left,l), form(right,r)
        ab = times(adj(l),times(cross,r))
        return mat(lambda i,j: aa[i][j]+bb[i][j]+ab[i][j]+ab[j][i].star())
    g = pair(ll,lr,rr)
    sea = pair(mat(lambda i,j: hl[i][j]-ll[i][j]*p),
               mat(lambda i,j: hr[i][j]-lr[i][j]*p),
               mat(lambda i,j: rr[i][j]*q-hr[i][j]))
    first = times(mat(lambda i,j: ID[i][j]-hl[i][j]*p),l)
    second = times(mat(lambda i,j: hr[i][j]*q-ID[i][j]),r)
    seacross = times(adj(E),mat(lambda i,j: first[i][j]+second[i][j]))
    sq=pair(mat(lambda i,j:ID[i][j]-hl[i][j]*(2*p)+ll[i][j]*(p*p)),
            mat(lambda i,j:hr[i][j]*q-ID[i][j]-lr[i][j]*(p*q)+hl[i][j]*p),
            mat(lambda i,j:rr[i][j]*(q*q)-hr[i][j]*(2*q)+ID[i][j]))
    cube=pair(mat(lambda i,j:SA[i][j]-ID[i][j]*(2*p)+hl[i][j]*(3*p*p)-ll[i][j]*(p*p*p)),
              mat(lambda i,j:-SA[i][j]+ID[i][j]*(p-q)+(hr[i][j]*(q*q*q)-hl[i][j]*(p*p*p))/(p+q)),
              mat(lambda i,j:SA[i][j]+ID[i][j]*(2*q)-hr[i][j]*(3*q*q)+rr[i][j]*(q*q*q)))
    left2=mat(lambda i,j:SA[i][j]-ID[i][j]*p+hl[i][j]*(p*p))
    right2=mat(lambda i,j:-SA[i][j]-ID[i][j]*q+hr[i][j]*(q*q))
    l2,r2=times(left2,l),times(right2,r)
    global A2,cub
    A2=mat(lambda i,j:l2[i][j]+r2[i][j])
    cub=cube
    return (g[0][0].real()-1,g[1][1].real()-1,g[0][1],sea,seacross,sq)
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
    h,k,w,b,cross,sq=graph(*start)
    g=[[Z(1+h),w],[w.star(),Z(1+k)]]
    ell=(2+h+k-((2+h+k)*(2+h+k)-4*w.norm()).sqrt())/2
    t,u=(1+k-ell)/det(g),(1+h-ell)/det(g)
    v=[[Z(1),-w*u/(1+u*(1+h))],[-w.star()*t/(1+t*(1+k)),Z(1)]]
    norms=form(g,v)
    v=mat(lambda i,j:v[i][j]/norms[j][j].real().sqrt())
    U=[[Z(R1),Z(T1)],[Z(0),Z(R3)]]
    B=times(adj(U),times(E,v))
    C=times(adj(U),times(E,times(cross,v)))
    M=form(ID,U)
    Q=mat(lambda i,j:ID[i][j]-M[i][j])
    inv=[[Q[1][1],-Q[0][1]],[-Q[1][0],Q[0][0]]]
    costs=form(inv,C)
    sea=form(b,v)
    raw=form(mat(lambda i,j:b[i][j]-sq[i][j]),v)
    ax,ay=[ETA*(sea[i][i].real()+form(ID,B)[i][i].real()/2) for i in R]
    print(t,u,ax,ay,(1+ETA*DIST*(t*(1-ay)+u*ax))/2)
    for i in R:
        print(raw[i][i].real(),costs[i][i].real()/det(Q),raw[i][i].real()-costs[i][i].real()/det(Q))
    beta=times(inv,C)
    beta=mat(lambda i,j:beta[i][j]/det(Q))
    cross2=times(adj(U),times(A2,v))
    term=times(adj(beta),mat(lambda i,j:C[i][j]-cross2[i][j]))
    fin=form(form(SA,U),beta)
    pol=form(mat(lambda i,j:b[i][j]-sq[i][j]*2+cub[i][j]),v)
    for i in R:
        k0=raw[i][i].real()-costs[i][i].real()/det(Q)
        neg=(pol[i][i]+fin[i][i]-term[i][i]-term[i][i].star()).real()
        print('negative weight',neg/k0)
        if i==0:
            check(k0.lo*10000>593*D and (neg/k0).lo*1000>464*D and (neg/k0).hi*1000<465*D,'balance')
            kx=k0
            occupation=neg/k0
    w=I(23)/100
    # Perturb normalized exterior mode by <=.003, phase cosine >=.99.
    def score(portmean,H):
        L=t*(1-ay)+u*(ax-portmean)
        return (1+ETA*DIST*(t*(1-ay)+u*ax+(2*u*H*w-L*w*w)/(1+w*w)))/2
    raw=score(ETA*occupation,ETA*kx.sqrt())
    ideal=score(1-ETA+ETA*occupation,ETA*kx.sqrt())
    robust=score(1-ETA+ETA*(occupation-I(6)/1000),ETA*(kx.sqrt()-I(3)/1000)*99/100)
    print('raw trial',raw,'converted',ideal,'robust floor',robust)
    check(robust.lo*100000>67400*D,'robust success')
    for fill in (0,1):
        for capture in (I(999)/1000,I(99)/100):
            floor=score(1-ETA+ETA*(capture*(occupation-I(6)/1000)+(1-capture)*fill),ETA*capture.sqrt()*(kx.sqrt()-I(3)/1000)*99/100)
            print("fill",fill,"capture",capture,"floor",floor)
            check(floor.lo*100000>67399*D,"capture")
    def prob(p,above):
        n=100000
        mode=(n+1)*p//100000
        total=[0,0];event=[0,0]
        for direction in (1,-1):
            a=b=10**32
            for i in range(mode,n+1 if direction==1 else -1,direction):
                if direction==1 or i!=mode:
                    total[0]+=a;total[1]+=b
                    if (i>=67130)==above:
                        event[0]+=a;event[1]+=b
                if direction==1:num,den=(n-i)*p,(i+1)*(100000-p)
                else:num,den=i*(100000-p),(n-i+1)*p
                a=a*num//den;b=(b*num+den-1)//den
        upper=event[1]*10**8//total[0]+1
        print('upper error in 1e-8 units',upper)
        check(upper<5000000,'tail')
    prob(66874,True)
    prob(67390,False)
    lower=Fr(49,100)*sum(Fr(25**k,factorial(k)) for k in range(60))/(4*Fr(22,7)**2)
    check(lower>8*10**8,'arch cost')
    print('width 50 arch lower energy in h/T',int(lower))
