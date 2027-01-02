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
    return (g[0][0].real()-1,g[1][1].real()-1,g[0][1],sea,seacross)


def curvature(f,h,k,mod,vol):
    s = ((2+h+k)*(2+h+k)-4*mod*mod).sqrt()
    ell = (2+h+k-s)/2
    b = mod/s+f*vol
    mu = f-ell/s-(1+ETA+((1-ETA)*(1-ETA)+4*b*b).sqrt())/2
    return mu,ell,s


def trial(params,keep):
    a,n,m,z = params
    h,k,w,b,cross = graph(*params)
    a1,a2 = b[0][0].real(),b[1][1].real()
    if keep:
        fh,fk = (1+ETA*(a1-A0))/(1+h), (1+k+ETA*(A0-a2))/(1+k)
        return (I(max(fh.lo,fk.lo),max(fh.hi,fk.hi)),I(0),I(0),Z(0)),(h,k,fh,fk,b,cross)
    vol,mod = (h*k-w.norm()).sqrt(),w.norm().sqrt()
    _,ell,s = curvature(a,h,k,mod,vol)
    f = (1+k-ell+ETA*(a1-a2))/(1+h+k+h*k-w.norm())
    return (f,f*k-ell/s,f*h-ell/s,-w*(f-I(1)/s)),(h,k,w,b,mod,vol)


def peak(start):
    h,k,w,b,cross=graph(*start)
    pad=I(-4*10**93,4*10**93)
    def inflate(z): return z+Z(pad,pad)
    h,k,w=h+pad,k+pad,inflate(w)
    b=mat(lambda i,j: inflate(b[i][j]))
    cross=mat(lambda i,j: inflate(cross[i][j]))
    g=[[Z(1+h),w],[w.star(),Z(1+k)]]
    ell=(2+h+k-((2+h+k)*(2+h+k)-4*w.norm()).sqrt())/2
    t,u=(1+k-ell)/det(g),(1+h-ell)/det(g)
    v=[[Z(1),-w*u/(1+u*(1+h))],[-w.star()*t/(1+t*(1+k)),Z(1)]]
    norms=form(g,v)
    v=mat(lambda i,j:v[i][j]/norms[j][j].real().sqrt())
    P=form(ID,v)
    nr=(P[0][0].real()-t*t).sqrt()
    ns=(P[1][1].real()-u*u).sqrt()
    overlap=P[0][1]
    ab=overlap.norm().sqrt()
    phase=overlap.star()/ab
    den=(2+2*ab/(nr*ns)).sqrt()
    sea=form(SA,E)
    full=[sea[i]+cross[i] for i in R]+[adj(cross)[i]+b[i] for i in R]
    x,y=([Z(0),Z(0),v[0][j],v[1][j]] for j in R)
    def residual(i,j):
        if i<2: return v[i][j]*(1-2*i)
        return v[i-2][j]*(-t if j==0 else u)
    z=[(residual(i,0)/nr+phase*residual(i,1)/ns)/den for i in range(4)]

    from itertools import combinations
    other=(2-2*ab/(nr*ns)).sqrt()
    print('difference norm',other)
    modes=[x,y,z,[(residual(i,0)/nr-phase*residual(i,1)/ns)/other for i in range(4)]]
    def kernel(a,beta):
        coef=[[Z(R1)*a+Z(T1)*beta,Z(0)],[Z(R3)*beta,Z(0)]]
        sig=[row[0] for row in times(adj(E),coef)]*2
        def entry(l,r):
            return sum(l[i].star()*(full[i][j]+sig[i]*sig[j].star())*r[j] for i in range(4) for j in range(4))
        return [[entry(l,r) for r in modes] for l in modes]
    def determinant(m):
        if not m:return Z(1)
        return sum(a*determinant([row[:j]+row[j+1:] for row in m[1:]])*(-1)**j for j,a in enumerate(m[0]))
    def fock(k,n):
        def elem(a,b):
            rest=tuple(i for i in range(n) if i not in b)
            return determinant([[k[i][j] if j in b else Z(int(t>=len(a) and i==j))-k[i][j] for j in b+rest] for t,i in enumerate(a+rest)])
        return {(a,b):elem(a,b) for r in range(n+1) for a in combinations(range(n),r) for b in combinations(range(n),r)}
    def state(k):
        f=fock(k,4)
        for (a,b),v in f.items():
            rest=set(range(4))-set(a)-set(b)
            alt=sum(determinant([[k[i][j] for j in b+c] for i in a+c])*(-1)**r
                    for r in range(len(rest)+1) for c in combinations(sorted(rest),r))
            diff=(v-alt).real()
            check(diff.lo<=0<=diff.hi,'Wick inclusion exclusion')
            check((v-f[b,a].star()).real().lo<=0<=(v-f[b,a].star()).x.hi,'Hermitian')
        check((f[(0,),(1,)]+f[(0,2),(1,2)]+f[(0,3),(1,3)]+f[(0,2,3),(1,2,3)]-k[0][1]).norm().lo<=0,'coherence')
        for (a,b),v in fock(k,3).items():
            (v-f[a,b]-f[a+(3,),b+(3,)]).real()
            h=(v-f[a,b]-f[a+(3,),b+(3,)]).x
            check(h.lo<=0<=h.hi,'partial trace')
        h=sum(v for (a,b),v in f.items() if a==b).real()
        check(h.lo<=D<=h.hi,'normalization')
        return f
    fs=[state(kernel(*args)) for args in [(Z(1)/SQ,Z(0,s)/SQ) for s in (1,-1)]+[(Z(1),Z(0)),(Z(0),Z(1))]]
    J=range(2)
    H=[[I(0),I(0)] for _ in J]
    G=[[Z(0),Z(0)] for _ in J]
    for r in range(5):
        labels=list(combinations(range(4),r))
        n=len(labels)
        ix=range(n)
        def M(fn):return [[fn(i,j) for j in ix] for i in ix]
        def prod(a,b):return M(lambda i,j:sum(a[i][l]*b[l][j] for l in ix))
        def trace(a,b):return sum(a[i][j]*b[j][i] for i in ix for j in ix)
        def val(i,j,k):return fs[k][labels[i],labels[j]]
        rho=M(lambda i,j:(val(i,j,0)+val(i,j,1))/2)
        ds=[M(lambda i,j:(val(i,j,k)-val(i,j,k+1))/2) for k in (0,2)]
        def coords(a):return [a[i][i].x for i in ix]+[v for i,j in combinations(ix,2) for v in (a[i][j].x,a[i][j].y)]
        def herm(v):
            a=M(lambda i,j:Z(v[i]) if i==j else Z(0))
            for t,(i,j) in enumerate(combinations(ix,2)):
                a[i][j]=Z(v[n+2*t],v[n+2*t+1])
                a[j][i]=a[i][j].star()
            return a
        def action(a):
            b=prod(rho,a)
            return coords(M(lambda i,j:b[i][j]+b[j][i].star()))
        rr=range(n*n)
        cols=[action(herm([I(int(i==j)) for i in rr])) for j in rr]
        rows=[[v[i].point() for v in cols]+[coords(d)[i].point()*2 for d in ds] for i in rr]
        for i in rr:
            rows[i]=[(v/rows[i][i]).point() for v in rows[i]]
            for j in rr:
                if j!=i:rows[j]=[(x-rows[j][i]*y).point() for x,y in zip(rows[j],rows[i])]
        L=[herm([row[n*n+j] for row in rows]) for j in J]
        for i in J:
            for j in J:
                H[i][j]+=trace(ds[i],L[j]).real()
                G[i][j]+=trace(rho,prod(L[i],L[j]))
    d=H[0][0]*H[1][1]-H[0][1]*H[1][0]
    B=[[H[1][1]/d,-H[1][0]/d],[-H[0][1]/d,H[0][0]/d]]
    def gram(i,j):return sum(G[k][l]*B[i][k]*B[j][l] for k in J for l in J)
    print("diagonal",gram(0,0).real(),gram(1,1).real())
    check(gram(0,0).real().hi*10000<39172*D and gram(1,1).real().hi*1000<1066*D,"component caps")
    cost=gram(0,0).real()+gram(1,1).real()/200
    im=gram(0,1).y
    upper=cost+2*I(0,max(-im.lo,im.hi))/I(200).sqrt()
    check(d.lo>0 and upper.hi*1000000<3935083*D,'strict improvement')
    print('response determinant',d,'uncentered',cost,'imaginary',im,'upper',upper)
def optimize(keep):
    start = I(11)/10,I(0),I(0),Z(0)
    for step in range(25):
        nxt,_ = trial(start,keep)
        start = tuple(v.point() for v in nxt)
    (f,n1,m1,z1),rest = trial(start,keep)
    a,n,m,z = start
    if not keep: peak(start)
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
    optimize(False)
    eps=Fr(7,1000)
    gap=(1-eps)*Fr(3994154,10**6)-(1+eps)*Fr(3935083,10**6)
    assert gap>Fr(35,10000)
    risk=Fr(39172,10000)*28/27+Fr(1066,1000)*28/200
    assert risk<Fr(4212,1000)
    print('scaled gap',gap,'risk coefficient',risk)
    # ABBA with pilot loading 1 and signal loading 2, constant plus linear.
    s=[0,1,1,0]
    f=[1+x for x in s]
    r=[x-Fr(2,5)*y for x,y in zip(s,f)]
    assert sum(x*y for x,y in zip(r,f))==sum(x*y*(2*i-3) for i,(x,y) in enumerate(zip(r,f)))==0
    assert sum(x*x for x in r)==Fr(2,5)
    print('100000 slots R',25000*sum(x*x for x in r))
