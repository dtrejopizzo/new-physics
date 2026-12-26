"""Four-sine receiver. Reviewed interval input core from phase 014 rotation.py."""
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



N = 4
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





# The four phased sine components below use one-based frequencies.


# Each pair is (real, imaginary), before Gram-Schmidt of the analyzer rows.
H = (((0,3), (-1,-4), (2,1), (0,-2)),
     ((-3,0), (4,0), (0,1), (0,-2)),
     ((-2,3), (-4,0), (-4,-3), (-4,3)))
GRAM = (9700940527700345,-457423444130659,1494421591941238)
V = I(133)/1000
DELTA = I(48)/10000
WORDS = '111 110 101 011 100 010 001 000'.split()
SITES = (4,3,1,0)
CENTER = 2


def dot(a,b):
    check(len(a)==len(b),'dot')
    return sum(x*y for x,y in zip(a,b))


def scale(a,t):
    return [x*t for x in a]


def sub(a,b):
    return [x-y for x,y in zip(a,b)]


def cross(a,b):
    return [a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1))]


def norm(x):
    return dot(x,x).sqrt()


def strict(*margins):
    for x in margins:
        check(x.lo>0,'margin '+str(x))


def near(a,b):
    e=a-b
    check(e.lo<=0<=e.hi and max(-e.lo,e.hi)<D//10**19,'identity '+str(e))


def conj(a):
    return [x.star() for x in a]


def gates():
    h=[]
    for v in H:
        z=[Z(*a) for a in v]
        for u in h:
            z=sub(z,scale(u,dot(z,conj(u))))
        h.append(scale(z,I(1)/dot(z,conj(z)).real().sqrt()))
    for i,a in enumerate(h):
        for j,b in enumerate(h):
            w=dot(a,conj(b))
            near(w.x,int(i==j))
            near(w.y,0)
    eta=[ETA,ETA,I(3)/10]
    g=[scale(a,e.sqrt()) for a,e in zip(h,eta)]
    deriv=[dot(W,[x.norm() for x in a]) for a in g]
    mass=ln(I(5))*2-ln(I(7)/10)
    weighted=sum(b/(1-e) for b,e in zip(deriv,eta))
    c=weighted-mass*mass*mass/4
    theta=I(5)/(112*PI)
    U2=mass+theta*theta*c
    peak=(mass*c).sqrt().sqrt()
    peak_u=peak+theta*((weighted*2*N).sqrt()+peak*peak*peak/2)
    print('drive m C U2 peaks',mass,c,U2,peak,peak_u)
    strict(I(3718)/1000-U2)
    return g


def raw(g):
    phase=[Z(0,1) if i%2 else Z(1) for i in indices]
    sea0=sea()
    proj=[[(phase[i].star()*sea0[i][j]*phase[j]).real() for j in indices] for i in indices]
    signals=[[(p.star()*x).real() for p,x in zip(phase,signal(j))] for j in (1,3)]
    K=[[dot(r,[dot(conj(s),l) for l in proj]) for s in g] for r in g]
    U=[[dot(r,h) for h in signals] for r in g]
    def probs(a,b):
        y=[u*a+v*b for u,v in U]
        mat=[[z+i*j.star() for z,j in zip(row,y)] for row,i in zip(K,y)]
        X,Y,T=[mat[i][i].real() for i in range(3)]
        P,Q,S=mat[0][1],mat[0][2],mat[1][2]
        d=X*Y-P.norm()
        e=X*T-Q.norm()
        f=Y*T-S.norm()
        all3=T*d-X*S.norm()-Y*Q.norm()+2*(P*S*Q.star()).x
        return [all3,d-all3,e-all3,f-all3,X-d-e+all3,Y-d-f+all3,
                T-e-f+all3,1-X-Y-T+d+e+f-all3]
    s=Z(1)/SQ
    states=((1,0),(0,1),(s,s),(s,Z(0,1)/SQ),(s,Z(0,-1)/SQ),(0,0))
    rows=[]
    for label,(a,b,x,y,u,z) in zip(WORDS,zip(*(probs(*c) for c in states))):
        w=(a+b)/2
        near((u+y)/2,w)
        row=[w,x-w,(a-b)/2,y-w,z]
        strict(w-I(237)/10000,w-norm(row[1:4]),z)
        print('word',label,*row)
        rows.append(row)
    for col,j in zip(zip(*rows),[1,0,0,0,1]):
        near(sum(col),j)
    return rows[:-1]


def inv(a):
    check(a.hi<0 or a.lo>0,'inverse')
    return I(1)/a if a.lo>0 else -(I(1)/(-a))


def face(P,Y,ids):
    # Return affine barycentric coordinates and the affine price.
    a,b,c,d=[P[i] for i in ids]
    u,v,w=[sub(x,d) for x in (a,b,c)]
    s=inv(dot(u,cross(v,w)))
    grad=[scale(r,s) for r in (cross(v,w),cross(w,u),cross(u,v))]
    coords=[[-dot(r,d)]+r for r in grad]
    coords.append(sub([I(1)]+[I(0)]*3,[sum(t) for t in zip(*coords)]))
    price=[dot(col,[Y[i] for i in ids]) for col in zip(*coords)]
    for i in ids:
        near(dot(price,[I(1)]+P[i]),Y[i])
    return coords,price


def calc(forms,x):
    return [dot(z,[I(1)]+x) for z in forms]


def check_face(P,Y,ids):
    coeff,price=face(P,Y,ids)
    margins=[y-dot(price,[I(1)]+p) for i,(p,y) in enumerate(zip(P,Y)) if i not in ids]
    strict(*margins)
    print('face',''.join(map(str,ids)),*price,'slacks',*margins)
    return coeff,price


def cutoff(q):
    z=q*(2**24)
    n=(z.lo+D//2)//D
    check(2*z.lo>(2*n-1)*D and 2*z.hi<(2*n+1)*D and 0<=n<=2**24,'cutoff')
    return n


def main():
    rows=raw(gates())
    W0=[r[0] for r in rows]
    off=[r[4] for r in rows]
    P=[scale(r[1:4],I(1)/r[0]) for r in rows]
    Y=[r[4]/r[0] for r in rows]
    o=P[CENTER]
    strict(*[point[2]+I(112)/1000 for point in P])
    coords,cost=face(P,Y,SITES)
    a=calc(coords,o)
    depth=dot(cost,[I(1)]+o)-Y[CENTER]
    strict(*a,depth-DELTA,V-norm(o))
    print('center',*o,'norm',norm(o),'weights',*a,'depth',depth)
    L=[]
    for i in SITES:
        ids=tuple(j for j in range(5) if j!=i)
        L.append(check_face(P,Y,ids)[1])
    slopes=[sub(q[1:],L[-1][1:]) for q in L[:3]]
    det3=dot(slopes[0],cross(slopes[1],slopes[2]))
    print('slope determinant',det3)
    strict(det3*det3)
    # Check four physical ensemble weights and signs on failure separately in the proof.
    strict(*[I(8)+q[0]-norm(q[1:]) for q in L])
    z=scale(o,I(1)/norm(o))
    x=cross(z,[I(0),I(0),I(1)])
    x=scale(x,I(1)/norm(x))
    y=cross(z,x)
    half=[I(17)/1000,I(7)/1000]
    half.append((V*V-dot(half,half)).sqrt())
    print('box',*half)
    def in_box(p):
        for axis,b in zip((x,y,z),half):
            h=dot(axis,p)
            strict(b+h,b-h)
    in_box(o)
    bits=tuple(tuple((j>>i)&1 for i in range(4)) for j in range(16))
    laws=[[],[]]
    for b in bits:
        avg=dot(a,b)
        e=(DELTA/depth)
        local=[v*(1+e*(avg-k)) for v,k in zip(a,b)]
        strict(*local)
        p=[dot(col,local) for col in zip(*(P[i] for i in SITES))]
        strict(V-norm(p))
        in_box(p)
        coeff=[I(0)]*7
        for i,r,k in zip(SITES,a,b):
            coeff[i]=r*e*(max(b)-k)
        coeff[CENTER]=1-e*(max(b)-avg)
        ell=calc(L,p)
        for i in range(4):
            near(ell[i]-ell[3],DELTA*(b[i]-b[3]))
        near(dot(coeff,Y),ell[b.index(max(b))])
        for col,ref in zip(zip(*P),p):
            near(dot(col,coeff),ref)
        near(sum(coeff),1)
        print('point',''.join(map(str,b)),*p,'radius',norm(p))
        laws[sum(b)%2].append((p,coeff))
    ga,gb,gc=[I(n*D//10**16,(n+1)*D//10**16) for n in GRAM]
    temporal=scale([2*gb,ga-gc,I(0)],V/(ga+gc))
    cases=(('spatial',I(11)/100,I(1)/10,[I(0)]*3,(1,3,4,6)),
           ('temporal',I(65)/1000,I(4)/5,temporal,(1,2,3,4)))
    for name,t,alpha,m,ids in cases:
        q=scale(sub(m,scale(o,alpha)),I(1)/(1-alpha))
        strict(V-norm(q))
        coords,rule=check_face(P,Y,ids)
        residual=calc(coords,q)
        strict(*residual)
        print(name,'residual',*q,'barycentric',*residual)
        h=[I(0)]*7
        for j,b in zip(ids,residual):
            h[j]=b
        base=[t*(alpha*int(i==CENTER)+(1-alpha)*u)/w for i,(u,w) in enumerate(zip(h,W0))]
        ceiling=I(92)/100 if name=="spatial" else I(96)/100
        strict(*[ceiling-q0 for q0 in base])
        print(name,'junction loads',*base)
        out=[]
        for k,law in enumerate(laws):
            avg=[sum(c)/8 for c in zip(*(r[1] for r in law))]
            for col,ref in zip(zip(*(l[0] for l in law)),o):
                near(sum(col)/8,ref)
            loads=[t*(alpha*v+(1-alpha)*u)/w for v,u,w in zip(avg,h,W0)]
            strict(*[I(92)/100-z for z in loads])
            price=dot(loads,off)
            print(name,k,'price',price,'loads',*loads)
            print(name,k,'ticks',*[cutoff(z) for z in loads])
            out.append((price,loads,avg))
        ticks=[cutoff(b)-cutoff(a) for a,b in zip(out[0][1],out[1][1])]
        tickrange=I(max(ticks+[0])-min(ticks+[0]))/(2**24)
        rounded=dot(off,ticks)/(2**24)
        print(name,'rounded gap range',rounded,tickrange)
        strict((I(8)/1000 if name=='spatial' else I(38)/1000)-tickrange)
        change=sub(out[1][1],out[0][1])
        eps=out[1][0]-out[0][0]
        predicted=t*alpha*DELTA/8
        # The residual is identical in both arms. Cancel before differencing.
        near(t*alpha*dot(sub(out[1][2],out[0][2]),Y),predicted)
        check(eps.lo<=predicted.lo<=predicted.hi<=eps.hi,'independent enclosure')
        print(name,'gap',eps,'contrast range',I(min(0,min(v.lo for v in change)),max(0,max(v.hi for v in change))))
    print('PASS')


if __name__=='__main__':
    main()
