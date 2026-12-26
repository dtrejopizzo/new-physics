"""Three-level interval certificate. Interval input core from phase 012 search.py."""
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
    check(max(z.hi, -z.lo)*100 < 34*D, 'log argument')
    check(3*34**801*D < 801*100**801, 'log tail')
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



N = 21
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





# Signed sine coefficients, in millionths. Index 1 is the first sine.
PULSES = [[35804,286220,-766023,-557635,122842,-53112,25218,-15599,10916,-5905,6563,-2628,4576,-1341,3439,-768,2722,-470,2295,-275,2356],[-303946,775810,-109458,470400,-170140,154000,-51562,92950,-21305,61827,-9979,43545,-4968,31976,-2418,24263,-842,18921,564,15137,3785],[840578,439248,243182,-13667,113356,-89008,70838,-72723,41074,-55579,25085,-42376,16155,-32727,10780,-25705,7212,-20564,4369,-16794,77]]
THIRD = 504819
REFLECTED = [[44589,274290,-769436,-553736,147417,-32772,30348,-7005,13760,-1542,8454,-147,5924,200,4440,262,3487,260,2885,271,2786],[-309892,791691,-100899,449478,-169549,138975,-48870,85366,-19689,57064,-9046,40234,-4431,29520,-2126,22354,-725,17381,515,13848,3362],[828265,445378,264097,-39967,100169,-112530,66096,-82383,37574,-60001,22621,-44534,14426,-33830,9547,-26289,6306,-20873,3701,-16953,-364]]
SECOND_T = 491346
MIXED = [[35173,291960,-769579,-548551,132912,-39969,26969,-9618,12092,-2610,7479,-593,5316,26,4053,213,3243,269,2743,304,2756],[-307636,779994,-92483,467743,-172337,146972,-50232,89233,-20333,59408,-9373,41835,-4612,30709,-2229,23291,-773,18148,534,14496,3570],[834762,442373,253480,-26991,106397,-101157,68639,-77558,39399,-57698,23890,-43347,15311,-33187,10174,-25934,6764,-20685,4040,-16869,-126]]
MIXED_T = 497556

M=range(3)

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def ab(x):
    return I(max(0,x.lo,-x.hi),max(x.hi,-x.lo))

def cross(a,b):
    return [a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1))]

def sign(x):
    check(x.lo>0 or x.hi<0,'zero sign')
    return 1 if x.lo>0 else -1

def orth(arr):
    out=[]
    for r in arr:
        v=[I(q)/10**6 for q in r]
        for h in out:
            c=dot(h,v)
            v=[a-b*c for a,b in zip(v,h)]
        n=dot(v,v).sqrt()
        out.append([x/n for x in v])
    for i in M:
        for j in M:
            check(ab(dot(out[i],out[j])-int(i==j)).hi*10**26 < D,'orthogonal')
    return out

phase=[Z(0,1) if i%2 else Z(1) for i in indices]
sea0=sea()
A=[[(phase[i].star()*sea0[i][j]*phase[j]).real() for j in indices] for i in indices]
ps=[[(p.star()*x).real() for p,x in zip(phase,signal(j))] for j in (1,3)]
# Outward decimal endpoints from phase 012 target.txt
GINT=[9700940527700345,-457423444130659,1494421591941238]
RINT=[9482880979825124,589092347300554,1848839308339187,-2672441661696326]
def enclose(nums):
    return [I(n*D//10**16,(n+1)*D//10**16) for n in nums]
aa,bb,dd=enclose(GINT)
target=[(aa+dd)*2/5,bb*4/5,(aa-dd)*2/5,I(0)]
aa,bb,cc,dd=enclose(RINT)
a0=aa*aa+cc*cc
b0=bb*bb+dd*dd
event=[(a0+b0)/5,(aa*bb+cc*dd)*2/5,(a0-b0)/5,(bb*cc-aa*dd)/5]
words='111 110 101 100 011 010 001 000'.split()
theta=I(5)/(112*PI)

def timed(g):
    ag=[[dot(row,h) for row in A] for h in g]
    b,c,d,e,f,h=[dot(g[i],ag[j]) for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))]
    T=[[dot(row,p) for p in ps] for row in g]
    def probs(alpha,beta):
        i,j,k=[alpha*l+beta*m for l,m in T]
        X,Y,U=b+i.norm(),c+j.norm(),d+k.norm()
        P,Q,S=i*j.star()+e,i*k.star()+f,j*k.star()+h
        F,G=(X+Y)/2-P.y,(X+Y)/2+P.y
        J=X*Y-P.norm()
        L=F*U-(Q-S*Z(0,1)).norm()/2
        K=G*U-(Q+S*Z(0,1)).norm()/2
        W=U*J-X*S.norm()-Y*Q.norm()+2*(P*S*Q.star()).x
        res=[W,J-W,L-W,F-J-L+W,K-W,G-J-K+W,U-K-L+W,1-X-Y-U+J+K+L-W]
        check(min(q.lo for q in res)>0 and ab(sum(res)-1).hi*10**23<D,'law')
        return res
    p=Z(1)/SQ
    return [probs(*r) for r in ((Z(1),Z(0)),(Z(0),Z(1)),(p,p),(p,Z(0,1)/SQ),(p,Z(0,-1)/SQ),(Z(0),Z(0)))]

def sine_table(n):
    def val(i):
        i%=2*n
        if i>n: return -val(2*n-i)
        if i>n//2: return val(n-i)
        if not i:return I(0)
        x=PI*i/n
        u=x
        s=u
        for j in range(1,35):
            u=-u*x*x/((2*j)*(2*j+1))
            s=s+u
        check(2**71*10**65<factorial(71),'Taylor')
        return s+I(-D//10**65,D//10**65)
    return [val(i) for i in range(2*n)]

def adjugate(d):
    def cof(i,j):
        a,b=(j+1)%3,(j+2)%3
        c,e=(i+1)%3,(i+2)%3
        return d[a][c]*d[b][e]-d[a][e]*d[b][c]
    adj=[[cof(i,j) for j in M] for i in M]
    detD=sum(d[0][i]*adj[i][0] for i in M).real()
    check(detD.lo>0,'D')
    return adj,detD

def price(g,eta,n,m):
    # Gram of capture columns before the constant output rotation
    sn=sine_table(n)
    co=[[p.star()*a for p,a in zip(phase,row)] for row in g]
    def gram(j,deriv):
        f=[I(j)/n]+[sn[(k*j)%(2*n)]/(PI*k) for k in range(1,2*N+1)]
        sig=1 if deriv else -1
        F=[[f[abs(k-l)]+sig*f[k+l+2] for k in indices] for l in indices]
        c=[[a*(PI*(k+1)) if deriv else a for k,a in enumerate(row)] for row in co]
        a=[[dot(t,row) for row in F] for t in c]
        return [[dot(a[i],[z.star() for z in c[k]]) for k in M] for i in M]
    d=[[Z((1-eta[i]) if i==j else 0) for j in M] for i in M]
    hi=I(0)
    total=I(0)
    for i in range(n):
        left,l0=adjugate(d)
        P=gram(i+1,True)
        D1=gram(i+1,False)
        right=[[(d0+z) for d0,z in zip(r,t)] for r,t in zip(
            [[Z((1-eta[a]) if a==b else 0) for b in M] for a in M],D1)]
        part=[[(P[a][b]-prev[a][b]) if i else P[a][b] for b in M] for a in M]
        prev=P
        _,r0=adjugate(right)
        lhs=sum(left[a][b]*part[b][a] for a in M for b in M).real()/l0
        u=ln(r0/l0)
        hi=hi+lhs-u*u*u*(n*n)/4
        total=total+u
        d=right
    check(ab(total-m).hi*10**24<D,'mass')
    return hi

def run(table,tau,v,cell):
    t=I(tau)/10**6
    eta=[ETA,ETA,t]
    xyz=orth(table)
    g=[[a*e.sqrt() for a in row] for e,row in zip(eta,xyz)]
    mass=2*ln(I(5))-ln(1-t)
    B=[dot(W,[x*x for x in row]) for row in g]
    C=sum(b*(1+e*5/2) for e,b in zip(eta,B))-mass*mass*mass/4
    print('third',t,'weighted B',*B)
    print('reflection RMS bound',(mass+theta*theta*C).sqrt())
    if cell:
        for n in (4,8,16):
            C=price(g,eta,n,mass)
            print('cells',n,'C upper',C,'RMS bound',(mass+theta*theta*C).sqrt())
    if table is PULSES:
        check((mass+theta*theta*C).lo>4*D,'failed upper certificate')
        print('unresolved by cost bound, rejected after independent price check')
        return
    check((mass+theta*theta*C).hi<4*D,'command')
    cap=(mass*C).sqrt().sqrt()
    H=(sum(b/(1-e) for b,e in zip(B,eta))*2*N).sqrt()
    print('peaks upper',cap,cap+theta*(H+cap*cap*cap/2))
    laws=timed(g)
    def row(u,v,x,y,w,off):
        h=(u+v)/2
        check(ab((w+y)/2-h).hi*10**23 < D,'opposite sign')
        return [h,x-h,(u-v)/2,y-h,off]
    full=[row(*r) for r in zip(*laws)]
    rows=[[u+v for u,v in zip(*full[:2])],full[3],full[5],full[6]]
    for a,b in zip(rows[1][:3],rows[2][:3]):
        check(ab(a-b).hi*10**23<D,'symmetry')
    for a in (rows[0][3],rows[3][3],rows[1][3]+rows[2][3]):
        check(ab(a).hi*10**23<D,'normal')
    a,b,c=rows[0],[r+s for r,s in zip(rows[1],rows[2])],rows[3]
    cof=[cross(b,c),cross(c,a),cross(a,b)]
    det0=dot(a,cof[0])
    denom=rows[1][3]-rows[2][3]
    dual=[]
    for i,j in enumerate([0,1,1,2]):
        x=[v*sign(det0)/ab(det0) for v in cof[j]]
        x.append(I((0,1,-1,0)[i]*sign(denom))/ab(denom))
        dual.append(x)
    for i in range(4):
        for j in range(4):
            check(ab(sum(dual[k][i]*rows[k][j] for k in range(4))-int(i==j)).hi*10**21<D,'dual')
    radii=[z[0]/dot(z[1:],z[1:]).sqrt() for z in dual]
    print('radii',*radii)
    check(min(k.lo for k in radii)>v.hi,'strict visibility')
    def integrate(mu):
        return [z[0]*mu[0]+v*dot(z[1:],mu[1:]) for z in dual]
    q=integrate(target)
    r=integrate(event)
    check(max(i.hi for i in q)<D and all(k.lo>0 and k.hi<j.lo for k,j in zip(r,q)),'loads')
    print('v',v,'loads',*q)
    print('spatial q upper by group',*[I(1)/(ETA*z[0]) for z in dual])
    def cutoff(z):
        a=(2**20*z.lo+D//2)//D
        check(a==(2**20*z.hi+D//2)//D,'unique rounding')
        return a
    counts=[cutoff(i) for i in r]
    totalcounts=[cutoff(i) for i in q]
    print('event cutoffs',*counts,'total',*totalcounts)
    print('raw success',(1+sum(ab(r[3]) for r in full))/2)
    if table is MIXED:
        # Supporting face, sparse correction, integrated source-off dual.
        V=radii[0]
        coord=[[dot(z,line[:4]) for z in dual] for line in full]
        for j in (0,1,2,4):
            check(coord[j][0].lo>0,'charged halfspace')
        for j in (0,1,2,4):
            print('coordinates',words[j],*coord[j])
        f=coord[0]
        check(0<f[0].lo<=f[0].hi<D and f[1].hi<-D//100 and f[2].hi<-D//100
              and f[3].lo>D//100 and max(ab(x).hi for x in f)<D,'signed repair')
        low=[u[0]-V*dot(u[1:],u[1:]).sqrt() for u in dual]
        check(min(u.lo for u in low)>-D//10**5,'deficit')
        for i in range(4):
            for j in range(i):
                xy=[s+t for s,t in zip(dual[i],dual[j])]
                check((xy[0]-V*dot(xy[1:],xy[1:]).sqrt()).lo>D//100,'pair')
        print('deficit bounds',*low)
        loads=[z[0]*target[0]+V*dot(z[1:],target[1:]) for z in dual]
        check(max(u.hi for u in loads)<998*D//1000,'repair capacity')
        print('endpoint loads',*loads)
        # All seven charged words, any decoder. Coefficient order w,dx,dz,dy.
        lam=[I(k)/10**6 for k in [944852,127188,-951423,0]]
        penalty=I(0)
        for w in full[:-1]:
            x=w[4]-dot(lam,w[:4])
            penalty=penalty+I(min(0,x.lo),min(0,x.hi))
        slope=dot(lam[1:],target[1:])
        floor=lam[0]*target[0]+slope*v+penalty
        check(floor.lo>3781*D//10000,'background bound')
        print('off floor',floor,'slope',slope,'penalty',penalty)
        gap=dot(target[1:],target[1:]).sqrt()
        weak=target[0]-gap
        universal=(1-v)*gap
        check(universal.lo>28636*D//100000,'all-parent off')
        print('aperture vector',gap,'weak',weak,'all-parent off lower',universal)
        # Upper bound on spatial yield from the fourth coordinate.
        up=I(0)
        for w in coord[:-1]:
            up=up+I(max(0,w[3].lo),max(0,w[3].hi))
        print('spatial upper',up/(ETA*dual[3][0]))
        check((up/(ETA*dual[3][0])).hi<58*D//100,'spatial upper')
        # Two pyramids with a common base, order w,dx,dz.
        B,C=[[2*x for x in full[j][:4]] for j in (2,3)]
        def lift(j):
            col=[full[j],B,C]
            div=dot(cross(B,C),col[0])
            def row(i):
                return [z*sign(div)/ab(div) for z in cross(col[(i+1)%3],col[(i+2)%3])]
            u,b,c=[row(i) for i in range(3)]
            for i,vec in enumerate([u,b,c]):
                for k in range(3):
                    check(ab(dot(vec,col[k])-int(i==k)).hi*10**18<D,'pyramid')
            def floor0(f):
                return f[0]-V*dot(f[1:],f[1:]).sqrt()
            h=[B[3]*f+C[3]*g for f,g in zip(b,c)]+[I(1)]
            check(floor0(h).lo>0 and floor0(b).lo>=-D//10**16,'transverse')
            if j==6:
                check(ab(b[0]/dot(b[1:],b[1:]).sqrt()-V).hi*10**18<D,'same facet')
                check(floor0(c).lo>0,'inside')
            else:
                check(floor0(b).lo>0 and floor0([f-g/10 for f,g in zip(c,u)]).lo>0,'outer cap')
            print('pyramid',words[j],'y margin',floor0(h))
            for x in (u,b,c):print('form',*x)
            return u,b,c
        L,B0,C0=lift(6)
        P,B1,C1=lift(1)
        check(dot(L,full[0]).hi<0 and dot(L,full[1]).hi<0,'two other vertices')
        switch_radius=L[0]/dot(L[1:],L[1:]).sqrt()
        x=L[0]*target[0]
        y=dot(L[1:],target[1:])
        start=(x-1)/(-y)
        check(0<start.lo<start.hi<switch_radius.lo and switch_radius.hi<V.lo,'switch')
        for z in (I(0),start):
            for a in (B0,C0):
                check((a[0]*target[0]+z*dot(a[1:],target[1:])).hi<D,'small visibility load')
        print('temporal capacity',x,y,'switch',start,'zero q',I(1)/x)
        fac=V/switch_radius
        extra=(fac-1)*(fac-1)/(fac*4)
        check(extra.hi*100<D,'area cap')
        for a,b in [(B0,B1),(C0,C1)]:
            peak=a[0]+(b[0]-a[0])*I(-extra.hi,0)
            check(peak.hi<L[0].lo,'base capacity')
        check((-P[0]*extra).hi<L[0].lo and (ETA*L[0]).lo>D,'apex capacity')
        print('spatial switch',switch_radius,'extra',extra,'q plateau',I(1)/(ETA*L[0]),'endpoint',I(1)/(ETA*L[0]*(1+extra)))
    if cell:
        for name,line in zip(words,full):
            print('word',name,'w dx dz dy off',*line)
        for i,line in enumerate(dual):
            print('dual',i,*line)
    for j in (3,4,5):
        p0=laws[j]
        p=[p0[0]+p0[1],p0[3],p0[5],p0[6]]
        u=dot(p,r)
        h=dot(p,q)
        a=dot(p,counts)/2**20
        b=dot(p,totalcounts)/2**20
        if j!=5:
            s=1 if j==3 else -1
            d1=u-event[0]-s*v*event[3]
            d2=h-target[0]
            check(d1.lo<=0<=d1.hi and ab(d1).hi*10**14<D,'event')
            check(d2.lo<=0<=d2.hi and ab(d2).hi*10**14<D,'yield')
        print(('plus','minus','off')[j-3],'full',u,h,'digital',a,b)
    print('PASS')

run(REFLECTED,SECOND_T,I(1328)/10000,False)
run(PULSES,THIRD,I(134)/1000,True)
run(MIXED,MIXED_T,I(133)/1000,True)
