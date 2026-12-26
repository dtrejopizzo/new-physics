"""Rotation tests. Same constants and arithmetic as certificate.py. Interval input core from phase 012 search.py."""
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
        bz=(X-Y)*U-Q.norm()+S.norm()
        bx=2*(P.x*U-(Q*S.star()).x)
        return [bz,bx,X-Y-bz,2*P.x-bx]
    p=Z(1)/SQ
    return [probs(*r) for r in ((Z(1),Z(0)),(Z(0),Z(1)),(p,p),(p,Z(0,1)/SQ),(p,Z(0,-1)/SQ),(Z(0),Z(0)))]

def raw(u,v,x,y,w,off):
    h=(u+v)/2
    check(ab((w+y)/2-h).hi*10**23<D and ab(y-h).hi*10**23<D,'even tilt')
    return [h,x-h,(u-v)/2,off]
xyz=orth(TABLE)
weighted=[[a*e.sqrt() for a in row] for e,row in zip([ETA,ETA,I(TAU)/10**6],xyz)]
dbz,dbx,dcz,dcx=[raw(*r) for r in zip(*timed(weighted))]
def home(g):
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


def normal(u,v,x,y,w,off):
    h=(u+v)/2
    check(ab((w+y)/2-h).hi*10**23<D,'opposites')
    return [h,x-h,(u-v)/2,y-h,off]
rows=[normal(*r) for r in zip(*home(weighted))]
F,A1,B,C,G=[[x*(2 if i in (2,3) else 1) for x in rows[i]] for i in (0,1,2,3,6)]
div=dot(F,cross(C,G))
f,c,g=[[x*sign(div)/ab(div) for x in r] for r in (cross(C,G),cross(G,F),cross(F,C))]
u=[x*F[4]+y*C[4]+z*G[4] for x,y,z in zip(f,c,g)]
print("score",*u)
def bound(l,b):
    alpha=[(b*r[3]-dot(l,r))/C[3] for r in (dcz,dcx)]
    beta=[dot(l,r)-b*r[3]+B[3]*h for h,r in zip(alpha,(dbz,dbx))]
    margin=dot(l,B)-B[4]*b
    size=dot(beta,beta).sqrt()
    print('alpha',*alpha,'beta',*beta,'margin',margin,'radius',margin/size)
    return alpha,beta,margin
al,be,km=bound(u,1)
ag,bg,gm=bound(g,0)
af,bf,fm=bound(f,0)
print('Cz',*dcz,'Cx',*dcx)
check(km.lo>0 and gm.lo>0 and fm.lo>0,'margins')
for w,m in [(be,km),(bg,gm),(bf,fm)]:
    check(dot(w,w).hi<(m*m).lo,'all rotations')
check(ag[0].hi<0<ag[1].lo,'proper line')
k=dot(f,A1)/(-dot(g,A1))
check(k.lo>0,'apex')
d=[x+k*y for x,y in zip(f,g)]
ad=[x+k*y for x,y in zip(af,ag)]
def budget(p):
    return ((p[0]*p[0])*10**6/(133**2)-dot(p[1:],p[1:])).sqrt()
r,s=budget(f),budget(d)
det=ab(af[0]*ad[1]-af[1]*ad[0])
limits=[(ab(x)*r+ab(y)*s)/det for x,y in zip(ad[::-1],af[::-1])]
print('necessary budgets',r,s,'matrix',*af,*ad,'abs det',det)
print('box',*limits,'tan upper',dot(limits,limits).sqrt())
for l in [f,c,g]:
    check(sum(ab(x) for x in l).hi<200*D,'rule norm')
check(dot(limits,limits).sqrt().hi*10000<444*D,'tilt')
print('PASS')
