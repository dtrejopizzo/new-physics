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
    raw=[]
    def calc(a,beta):
        coef=[[Z(R1)*a+Z(T1)*beta,Z(0)],[Z(R3)*beta,Z(0)]]
        sig=[row[0] for row in times(adj(E),coef)]*2
        def element(l,r):
            return sum(l[i].star()*(full[i][j]+sig[i]*sig[j].star())*r[j] for i in range(4) for j in range(4))*ETA
        raw.append([[element(l,r) for r in (x,y,z)] for l in (x,y,z)])
        xx,yy,zz=[element(r,r).real() for r in (x,y,z)]
        xy=element(x,y)
        W=xy*zz-element(x,z)*element(z,y)
        return [xx+yy,xx*yy-xy.norm(),xx-yy,2*xy.x,-2*xy.y,(W*2-xy)*2]
    pairs=[[calc(Z(1)/SQ,Z(s)/SQ) for s in (1,-1)],
           [calc(Z(1)/SQ,Z(0,s)/SQ) for s in (1,-1)],
           (calc(Z(1),Z(0)),calc(Z(0),Z(1)))]
    ax=[]
    for pair in pairs:
        plus,minus=pair
        ax.append([(a-b)/2 for a,b in zip(plus,minus)])
    center=[(a+b)/2 for a,b in zip(plus,minus)]
    print("transverse",*[r[-1] for r in [center]+ax])
    off=ax[1][-1]
    length=(off.norm()+ax[1][2]*ax[1][2]).sqrt()
    for row in [center]+ax:
        row.append((row[2]*ax[1][2]+(row[-1]*off.star()).x)/length)
        print('N J Z X Y peak',*row[:5],row[-1])
    print('peak success',(1+ax[1][0]-2*ax[1][1]+ax[1][-1])/2)
    def det3(rows):
        a,b,c=rows
        return sum(a[j]*(b[(j+1)%3]*c[(j+2)%3]-b[(j+2)%3]*c[(j+1)%3]) for j in range(3))
    vol=det3([[r[j] for j in (0,1,-1)] for r in ax])
    # Remove radial charge changes, then solve passive slope matrix.
    r=[center]+ax
    mass=[v[0]-v[1]*2 for v in r]
    def col(v):
        return [v[j]-v[0]*mass[j]/mass[0] for j in (1,2,3)]
    pas=[[a[j] for a in r] for j in (3,4,2)]
    mc=[a[-2] for a in r]
    control=[pas[2],[x.x for x in mc],[x.y for x in mc]]
    base=[col(v) for v in pas]
    det0=det3(base)
    def divide(x,y):
        return x/y if y.lo>0 else (-x)/(-y)
    def coeff(v):
        return [divide(det3([col(v) if i==j else base[j] for j in range(3)]),det0) for i in range(3)]
    def dot(x,y): return sum(a*b for a,b in zip(x,y))
    s0=[a[0]/mass[0] for a in pas]
    check((1-dot(s0,s0)).lo>0,'passive interior')
    def pencil(inputs):
        b=[coeff(x) for x in inputs]
        mean=[dot(x,s0) for x in b]
        c=[x[0]/mass[0] for x in inputs]
        G=[[dot(x,y)-mean[i]*mean[j] for j,y in enumerate(b)] for i,x in enumerate(b)]
        H=[[I(int(i==j))-c[i]*c[j] for j in range(len(c))] for i in range(len(c))]
        check((1-dot(c,c)).lo>0,'controlled interior')
        return G,H
    G,H=pencil([[a[-1] for a in r]])
    print('peak resource',G[0][0]/H[0][0])
    for h in [I(1),I(4)/5]:
        G,H=pencil([control[0]]+[[x*h for x in v] for v in control[1:]])
        def pencil_at(a):
            return [[a*y-x for x,y in zip(g,k)] for g,k in zip(G,H)]
        def minor(m,i,j): return m[i][i]*m[j][j]-m[i][j]*m[j][i]
        m=pencil_at(I(1))
        check(m[1][1].lo>0 and minor(m,1,2).lo>0 and det3(m).hi<0,'one spike')
        low,high=1000000,2000000
        while high-low>1:
            a=(low+high)//2
            x=det3(pencil_at(I(a)/10**6))
            if x.hi<0: low=a
            elif x.lo>0: high=a
            else: break
        print('coherence',h,'lambda bracket',low,high)
        m=pencil_at(I(high)/10**6)
        check(m[0][0].lo>0 and minor(m,0,1).lo>0 and det3(m).lo>0,'upper')
        check(det3(pencil_at(I(low)/10**6)).hi<0,'lower')
    print('peak determinant',vol)
    check(vol.hi<0 or vol.lo>0,'rank')
    def words(r):
        n,j,z=r[0],r[1],r[-1]
        return [j,(n+z)/2-j,(n-z)/2-j,j-n]
    prob=words(center)
    idx=range(3)
    def matrix(f): return [[f(i,j) for j in idx] for i in idx]
    def inv(m):
        d=det3(m)
        def co(i,j):
            a,b=(i+1)%3,(i+2)%3
            c,d=(j+1)%3,(j+2)%3
            return m[a][c]*m[b][d]-m[a][d]*m[b][c]
        return matrix(lambda i,j:co(j,i)/d)
    def info(l,r,z,rotation=None):
        def probe(M):
            def entry(u,v):
                return sum(u[i].star()*M[i][j]*v[j] for i in idx for j in idx)
            p,q,a=entry(l,l).real(),entry(r,r).real(),entry(l,r)
            both=p*q-a.norm()
            signal=[2*a.x,-2*a.y,p-q]
            if rotation is not None:
                i,j,t=rotation
                n=entry(z,z).real()
                h=a*n-entry(l,z)*entry(z,r)
                occ=[2*h.x,-2*h.y,(p-q)*n-entry(l,z).norm()+entry(r,z).norm()]
                c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
                signal[i]+=(c-1)*occ[i]-s*occ[j]
                signal[j]+=(c-1)*occ[j]+s*occ[i]
            return [1-p-q+both,p+q-2*both,both]+signal
        rows=[probe(m) for m in raw]
        avg=[(x+y)/2 for x,y in zip(rows[0],rows[1])]
        jac=[[(x-y)/2 for x,y in zip(rows[k],rows[k+1])] for k in (0,2,4)]
        sector=matrix(lambda i,j:sum(jac[i][k]*jac[j][k]/avg[k] for k in idx))
        m=avg[1]
        s=[a/m for a in avg[3:]]
        check((1-dot(s,s)).lo>0,"conditional interior")
        d=[[a-b*row[1] for a,b in zip(row[3:],s)] for row in jac]
        g=matrix(lambda i,j:(dot(d[i],d[j])+dot(d[i],s)*dot(d[j],s)/(1-dot(s,s)))/m)
        return sector,g
    def trace(a,b):return sum(a[i][j]*b[j][i] for i in idx for j in idx)
    def tilt(i,j,a,b,rotation=None):
        cols=[[Z(int(k==p)) for k in idx] for p in range(2)]
        for k,t in [(0,Z(i,j)/10),(1,Z(a,b)/10)]:
            z=cols[k]
            y=cols[2] if len(cols)>2 else [Z(0),Z(0),Z(1)]
            n=(1+t.norm()).sqrt()
            cols[k]=[(v+u*t)/n for v,u in zip(z,y)]
            cols[2:]=[[(u-v*t.star())/n for v,u in zip(z,y)]]
        return info(*cols,rotation)
    sector0,g0=tilt(0,0,0,0)
    # Charge-one and conjugated charge-two blocks.
    def prod(a,b): return matrix(lambda i,j:sum(a[i][k]*b[k][j] for k in idx))
    def tr(a): return sum(a[i][i] for i in idx).real()
    def minus(a,b): return matrix(lambda i,j:a[i][j]-b[i][j])
    def plus(a,b): return matrix(lambda i,j:a[i][j]+b[i][j])
    def adjugate(a):
        def co(i,j):
            k,l=(i+1)%3,(i+2)%3
            c,d=(j+1)%3,(j+2)%3
            return a[k][c]*a[l][d]-a[k][d]*a[l][c]
        return matrix(lambda i,j:co(j,i))
    def blocks(a):
        m=adjugate(a)
        p=tr(prod(a,m))/3
        return matrix(lambda i,j:m[i][j]-(p if i==j else 0)),p
    def hcoords(a):
        return [a[i][i].real() for i in idx]+[x for i,j in ((0,1),(0,2),(1,2)) for x in (a[i][j].x,a[i][j].y)]
    def herm(v):
        def entry(i,j):
            if i==j:return Z(v[i])
            k=3+2*((0,1),(0,2),(1,2)).index((min(i,j),max(i,j)))
            return Z(v[k],v[k+1] if i<j else -v[k+1])
        return matrix(entry)
    def solve(r,d):
        def action(x):
            return plus(prod(x,r),prod(r,x))
        rr=range(9)
        cols=[hcoords(action(herm([I(int(i==j)) for i in rr]))) for j in rr]
        right=hcoords(d)
        m=[[cols[j][i] for j in rr]+[right[i]*2] for i in rr]
        for i in rr:
            a=m[i][i]
            m[i]=[x/a for x in m[i]]
            for j in rr:
                if i!=j:
                    m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
        return herm([row[-1] for row in m])
    def positive(a):
        return [a[0][0].real(),(a[0][0]*a[1][1]-a[0][1]*a[1][0]).real(),tr(prod(a,adjugate(a)))/3]
    states=[]
    def blocktest(data):
        rs,ps=zip(*map(blocks,data))
        rho=matrix(lambda i,j:(rs[0][i][j]+rs[1][i][j])/2)
        p=(ps[0]+ps[1])/2
        ds=[matrix(lambda i,j:(rs[k][i][j]-rs[k+1][i][j])/2) for k in (0,2,4)]
        dp=[(ps[k]-ps[k+1])/2 for k in (0,2,4)]
        L=[solve(rho,d) for d in ds]
        F=matrix(lambda i,j:tr(prod(ds[i],L[j]))+dp[i]*dp[j]/p)
        check(all(v.lo>0 for v in positive(matrix(lambda i,j:rho[i][j]-(I(1)/1000 if i==j else 0)))),"sector floor")
        check(sum(tr(prod(a,a)) for a in L).hi<4*D,"norm cap")
        print('block minors',*positive(rho))
        print('sld squares',*[tr(prod(a,a)) for a in L])
        states.append((rho,p,ds,dp,L))
        return L,F
    l1,f1=blocktest([matrix(lambda i,j:Z(int(i==j))-m[i][j]) for m in raw])
    l2,f2=blocktest(raw)
    def scalar_sub(a,v):return matrix(lambda i,j:a[i][j]-(v if i==j else 0))
    _,p0,d1,s0,_=states[0]
    _,p3,d2,s3,_=states[1]
    A=scalar_sub(d1[1],s3[1])
    B=scalar_sub(d2[1],s0[1])
    for a in [A,B]:
        for row in a:print('row',*row)
    print('scalar',s0[1]+s3[1])
    def mulvec(a,x):return [sum(t*v for t,v in zip(row,x)) for row in a]
    def outer(v):return matrix(lambda i,j:v[i]*v[j].star())
    def norm(v):
        t=sum(z.norm() for z in v).sqrt()
        return [(z/t).point() for z in v]
    def dotc(x,y):return sum(z.star()*w for z,w in zip(x,y))
    def snap(a):return matrix(lambda i,j:a[i][j].point())
    v1=[Z(0),Z(1),Z(0)]
    v2=[Z(1),Z(0),Z(0)]
    for it in range(300):
        P,R0=outer(v1),outer(v2)
        g=plus(minus(prod(P,snap(A)),prod(snap(A),P)),minus(prod(R0,snap(B)),prod(snap(B),R0)))
        def step(v):return [a+b*2 for a,b in zip(v,mulvec(g,v))]
        v1=norm(step(v1))
        tmp=step(v2)
        v2=norm([a-b*dotc(v1,tmp) for a,b in zip(tmp,v1)])
    H0=plus(prod(A,P),prod(B,R0))
    H=matrix(lambda i,j:-(H0[i][j]+H0[j][i].star())/2)
    print('candidate',tr(H)-s0[1]-s3[1])
    for h in (H,plus(H,A),plus(H,B)):print('witness minors',*positive(scalar_sub(h,-I(1)/100000)))
    U=scalar_sub(H,-I(1)/100000)
    check(all(v.lo>0 for a in (U,plus(U,A),plus(U,B)) for v in positive(a)),'negative majorant')
    negative=tr(U)-s0[1]-s3[1]
    check(negative.hi*1000<168*D,'negative cap')
    print('negative cap',negative)
    def minor(a,i,j):
        return [a[i][i].real(),a[j][j].real(),(a[i][i]*a[j][j]-a[i][j]*a[j][i]).real()]
    # Stationary relations replace the first row/column of H-A and second of H-B by exact zeros.
    T=[[A[0][0],A[0][1],Z(0)],[A[1][0],B[1][1],Z(0)],[Z(0),Z(0),Z(0)]]
    for h0,i,j in [(T,0,1),(minus(T,A),1,2),(minus(T,B),0,2)]:
        result=minor(h0,i,j)
        print('positive dual minors',*result)
        check(min(x.lo for x in result)>0,'positive dual')
    check((tr(T)+s0[1]+s3[1]).lo*1000>168*D,'strict sign ordering')
def optimize(keep):
    start = I(11)/10,I(0),I(0),Z(0)
    for step in range(25):
        nxt,_ = trial(start,keep)
        start = tuple(v.point() for v in nxt)
    (f,n1,m1,z1),rest = trial(start,keep)
    a,n,m,z = start
    if not keep: peak(start)
    print('retained' if keep else 'free', 'trial a,n,m,z', *start)
    if keep:
        h,k,fh,fk,b,cross = rest
        upper = []
        for name,score,column in (('h',fh,h),('k',fk,k)):
            cap = a.hi+max(0,((1+column)*(score-a)).hi)
            upper.append(cap)
            print('branch',name,'trial',score,'upper',I(cap,cap))
        bound = I(f.lo,max(upper))
        threshold = I(107)/100
        _,(ht,_,ft,_,_,_) = trial((threshold,n,m,z),True)
        check(ft.hi<threshold.lo and fk.lo>threshold.hi, 'strict branch selection')
        print('at 1.07, best h threshold value', (1+ht)*(ft-threshold))
        b = [[Z(A0),cross[0][1]],[cross[0][1].star(),b[1][1]]]
        h,w = I(0),Z(0)
    else:
        h,k,w,b,mod,vol = rest
        print('H,K,w',h,k,w)
        mu,_,_ = curvature(f,h,k,mod,vol)
        check(mu.lo>0 and f.lo>D, 'global curvature')
        x,y = a-f+n-n1,a-f+m-m1
        err2 = (h+k)*(x*x+y*y+2*(z-z1).norm())
        err = I(0,err2.hi).sqrt()
        radius = 2*err/mu
        change = (2*(h+k).sqrt()+radius)*radius
        bound = I(f.lo, (f+err2/mu).hi)
        pad = I(-change.hi, change.hi)
        hs,ks,ms = h+pad,k+pad,mod+pad
        mustar,_,_ = curvature(bound,hs,ks,ms,(hs*ks-ms*ms).sqrt())
        check(mustar.lo>0, 'uniqueness')
        print('trial mu',mu,'optimal mu',mustar)
        print('residual scaled by 1e18',err*10**18,'HS radius scaled by 1e18',radius*10**18)
    tv = ETA*DIST*bound
    success = (1+tv)/2
    check(success.hi-success.lo < D//10**7, 'design tolerance')
    print('f',bound,'TV',tv,'success',success)
    counts(h,k,w,b,f)
    return success


def counts(h,k,w,b,f):
    g = [[Z(1+h),w],[w.star(),Z(1+k)]]
    ell = (2+h+k-((2+h+k)*(2+h+k)-4*w.norm()).sqrt())/2
    t,u = (1+k-ell)/det(g),(1+h-ell)/det(g)
    v = [[Z(1),-w*u/(1+u*(1+h))],[-w.star()*t/(1+t*(1+k)),Z(1)]]
    norms = form(g,v)
    v = mat(lambda i,j: v[i][j]/norms[j][j].real().sqrt())
    normal = form(g,v)
    for i in R:
        for j in R:
            z = normal[i][j]-ID[i][j]
            check(z.x.lo<=0<=z.x.hi and z.y.lo<=0<=z.y.hi, 'orthogonality')
    laws = []
    for sign in (1,-1):
        coef = [[Z(R1,T1*sign)/SQ,Z(0)],[Z(0,R3*sign)/SQ,Z(0)]]
        signal = times(adj(E),coef)
        cov = mat(lambda i,j: b[i][j]+signal[i][0]*signal[j][0].star())
        ortho = form(cov,v)
        other = mat(lambda i,j: ID[i][j]-ortho[i][j])
        for test in (ortho,other):
            check(test[0][0].real().lo>0 and det(test).lo>0, 'contraction')
        x,y = [ETA*ortho[i][i].real() for i in R]
        both = ETA*ETA*det(ortho)
        law = [both,x-both,y-both,1-x-y+both]
        check(min(p.lo for p in law)>0 and sum(law).lo<=D<=sum(law).hi,'word law')
        print('+' if sign>0 else '-', '11 10 01 00',*law)
        laws.append(law)
    diff = [x-y for x,y in zip(*laws)]
    check(diff[1].lo>0 and max(diff[i].hi for i in (0,2,3))<0, 'decoder')
    equality = diff[1]-ETA*DIST*f
    check(equality.lo<=0<=equality.hi, 'TV vs word')
    def response(a,beta):
        coef=[[Z(R1)*a+Z(T1)*beta,Z(0)],[Z(R3)*beta,Z(0)]]
        sig=times(adj(E),coef)
        cov=mat(lambda i,j:b[i][j]+sig[i][0]*sig[j][0].star())
        mat2=form(cov,v)
        m,n=[ETA*mat2[i][i].real() for i in R]
        return [m+n,ETA*ETA*det(mat2),m-n]
    rows=[]
    for left,right in [((Z(1)/SQ,Z(1)/SQ),(Z(1)/SQ,Z(-1)/SQ)),
                       ((Z(1)/SQ,Z(0,1)/SQ),(Z(1)/SQ,Z(0,-1)/SQ)),
                       ((Z(1),Z(0)),(Z(0),Z(1)))]:
        rows.append([(a-b)/2 for a,b in zip(response(*left),response(*right))])
    a,b1,c=rows
    vol=sum(a[j]*(b1[(j+1)%3]*c[(j+2)%3]-b1[(j+2)%3]*c[(j+1)%3]) for j in range(3))
    for row in rows: print('Bloch axis',*row)
    print('response determinant',vol)
    if h.lo>0 and k.lo>0: check(vol.hi*10**6 < -172*D+ D//2,"trial determinant margin")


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
    baseline = optimize(True)
    best = optimize(False)
    check(best.lo>baseline.hi, 'separation')
    print('success increment',best-baseline)
    # Propagate deliberately loose optimizer perturbation and gate constants.
    delta=Fr(171,10**6)
    check(Fr(343,2000000)-18*Fr(1,10**8)>delta,'optimal determinant margin')
    angles=(Fr(6,100),Fr(15,100))
    def trig(a): return (1-a*a)/(1+a*a),2*a/(1+a*a)
    (c1,s1),(c2,s2)=map(trig,angles)
    volume=delta*(s2*c1-s1*c2)/(s2+s1)
    check(volume>Fr(72,10**6),'two-angle volume')
    for a in angles:
        co,si=trig(a)
        q=Fr(892,1000)
        w=Fr(976,10000)
        gain=Fr(302,2000)*(q*(co-1)+2*w*si)
        check(gain>Fr(25,10000),'success gain')
        print('tan',a,'gain exceeds',gain)
    print('selected absolute determinant exceeds',volume)
