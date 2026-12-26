"""Background certificate after pulse search. Interval input core from phase 012 search.py."""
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
TABLE = [[133220,178492,-855467,-461264,23798,-67768,-4632,-21409,-6067,-8562,-4531,-3906,-3051,-1990,-1944,-1108,-1129,-647,-441,-333,692],[-440644,698544,-143161,373842,-295399,120389,-152494,82961,-94275,61554,-62885,46722,-44040,36070,-31907,28332,-23600,22720,-17411,18801,-10963],[550880,679339,316793,-140539,251808,-73790,136973,-66320,87297,-54918,59286,-44462,42079,-35882,30829,-29147,23023,-23994,17103,-20247,10682]]
TAU = 491479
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
        for n in (56,):
            C=price(g,eta,n,mass)
            print('cells',n,'C upper',C,'RMS bound',(mass+theta*theta*C).sqrt())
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

    for name,line in zip(words,full):
        print('word',name,'w dx dz dy off',*line)
    for i,j in [(2,4),(3,5)]:
        for k in range(5):
            check(ab(full[i][k]-(-1 if k==3 else 1)*full[j][k]).hi*10**21 < D,'reflection')
    check(max(ab(full[i][3]).hi for i in (0,1,6,7))*10**21<D,'zero y')
    def scale(z,h):return [x*h for x in z]
    def sub(y,z):return [a-b for a,b in zip(y,z)]
    F,A1,B,C,G=[scale(full[i],2 if i in (2,3) else 1) for i in (0,1,2,3,6)]
    div=dot(F,cross(C,G))
    f,c,g=[scale(r,I(sign(div))/ab(div)) for r in (cross(C,G),cross(G,F),cross(F,C))]
    af,ac,ag=[dot(h,A1) for h in (f,c,g)]
    bf,bc,bg=[dot(h,B) for h in (f,c,g)]
    s=[a[4] for a in (F,C,G)]
    da,db=A1[4]-dot(s,[af,ac,ag]),B[4]-dot(s,[bf,bc,bg])
    print('A coords',af,ac,ag,'B coords',bf,bc,bg)
    print('penalties',da,db)
    check(min(z.lo for z in (af,ac,-ag,bf,bc,bg,B[3],C[3],da,-db))>0,'orientations')
    m,n,h=scale(f,I(1)/bf),scale(g,I(1)/bg),scale(g,I(-1)/(-ag))
    def floor(z):
        return z[0]-v*dot(z[1:],z[1:]).sqrt()
    cc=sub(c,scale(h,ac))
    floors=[floor(z) for z in (f,sub(f,scale(h,af)),c,cc,sub(c,scale(m,bc)))]
    floors+=[B[3]-bc*C[3]]+[floor(scale(z,C[3])+[I(1)]) for z in (c,cc)]
    check(min(z.lo for z in floors)>D//100000,'positive')
    print('margins',*floors)

    # Two central blocks. Then add 17 more reflected pairs to price A.
    def pair(k,x,y,positive=True):
        def at(z):
            a,b=z
            return k[0]*(a*a+b*b)+v*(k[2]*(a*a-b*b)+2*k[1]*a*b)
        tr=at(x)+at(y)
        if not positive:return ETA*tr/2
        det=x[0]*y[1]-x[1]*y[0]
        inc=(v*v*dot(k[1:],k[1:])-k[0]*k[0])*det*det
        check(inc.lo>0,'indefinite')
        gap=(tr*tr+4*inc).sqrt()
        return ETA*(tr+gap)*(tr+gap)/(gap*8)
    u0,u1=enclose(RINT)[:2],enclose(RINT)[2:]
    supply=pair(m,u0,u1,False)-pair(sub(m,n),u0,u1)+pair(scale(n,-1),u0,u1)
    check(supply.lo>D,'central supply')
    print('B supply',supply,'fraction',I(1)/supply)
    check(5**64*10**44<factorial(64) and 57**260*10**60<factorial(260),'remainders')
    def cosine(z,n):
        a=[I(1)]
        for i in range(2,n,2):
            a.append(-a[-1]*z*z/(i*(i-1)))
        return a
    def moments(a,n):
        return [sum(x/(2*k+2*j+1) for j,x in enumerate(a)) for k in range(n)]
    def poly(j):
        return [2*x*t for x,t in zip(cosine(PI,64),moments(cosine(PI*j/2,64),32))]
    mom=[moments(poly(j),130) for j in (1,3)]
    err=I(-D//10**41,D//10**41)
    r=[[dot(cosine(PI*j,260),row)+err for row in mom] for j in range(19)]
    for x,z in zip(r[0]+r[1],u0+u1):
        check(z.lo<=x.lo<=x.hi<=z.hi,'central projection')
    abar=sum(pair(h,x,y) for x,y in zip(r,r[1:]))
    rest=target[0]-sum(pair([I(1),I(0),I(0)],x,y,False) for x,y in zip(r,r[1:]))
    check(rest.lo>=0,'tail mass')
    coarse=rest*(-floor(scale(h,-1)))
    detfactor=v*v*dot(g[1:],g[1:])-g[0]*g[0]
    print('g for tail',*g,'det factor',detfactor)
    check(g[0].lo>D and g[1].hi<0 and g[2].hi<0 and (-ag).lo*5>2*D and
          0<detfactor.lo<=detfactor.hi<10*D,'tail hypotheses')
    excess=I(100*2*12**4)/(8*15*17**15)
    check(excess.hi<coarse.lo,'tail improvement')
    abar=abar+I(0,excess.hi)
    av=[dot(row,[target[0],v*target[1],v*target[2]]) for row in (f,c,g)]
    avg0=sub(av,[bf,bc,bg])
    avg=sub(avg0,scale([af,ac,ag],abar))
    check(all(0<z.lo<=z.hi<D for z in avg+avg0+[abar]),'capacity')
    relaxed=dot(avg0,s)+B[4]
    p=relaxed+abar*da
    print('unpriced tail centre',rest,'A error',excess)
    print('A average',abar,'F C G',*avg)
    print('integrated LP',relaxed,'surcharge',abar*da)
    print('full minimum',p)
    check(p.hi*100<37*D,'off gain')
    # 20-bit report/failure comparator for the off calibration alone.
    def round_to(z):
        a=(2**20*z.lo+D//2)//D
        b=(2**20*z.hi+D//2)//D
        return a,b
    print('20-bit ranges F A B C G',*[round_to(z) for z in (avg[0],abar,I(1),avg[1],avg[2])])
    print('PASS')

run(TABLE,TAU,I(133)/1000,True)
