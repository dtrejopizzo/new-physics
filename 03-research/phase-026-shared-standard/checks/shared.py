"""Single four-level preparation standard. Deterministic, no external inputs.
Run python3 -I -S -B -W error checks/shared.py. See CERTIFICATE.md.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt


def check(ok):
    if not ok:
        raise ArithmeticError("shared reference certificate failed")


class I:
    def __init__(self, a, b=None):
        self.l = F(a)
        self.u = F(a if b is None else b)
        check(self.l <= self.u)

    def __neg__(self):
        return I(-self.u, -self.l)

    def __add__(self, v):
        return I(self.l+v.l, self.u+v.u)

    def __sub__(self, v):
        return self+(-v)

    def __mul__(self, v):
        products = [x*y for x in (self.l, self.u) for y in (v.l, v.u)]
        return I(min(products), max(products))

    def __truediv__(self, v):
        check(v.l > 0)
        return self*I(1/v.u, 1/v.l)

    def absolute(self):
        return I(max(0, self.l, -self.u), max(self.u, -self.l))

    def square(self):
        v = self.absolute()
        return v*v

    def root(self):
        check(self.l >= 0)
        unit = 10**88
        a, b = (isqrt(q*unit**2//1) for q in (self.l, self.u))
        return I(F(a, unit), F(b+1, unit))

    def __str__(self):
        def fmt(a):
            return ("-" if a < 0 else "")+str(abs(a)//10**14)+"."+str(abs(a) % 10**14).zfill(14)
        check(self.u-self.l < F(1, 10**15))
        return "["+fmt(self.l*10**14//1)+", "+fmt(-(-self.u*10**14//1))+"]"


zero, one, two = I(0), I(1), I(2)



half, eta, rt = I("0.5"), I("0.8"), two.root()
scale = eta/(I(4)*rt)


def row(r, sigma, a=one):
    L, M, J, H = r
    return [a*L, -a*I(sigma)*H, a*I(sigma)*J, a*M]


def det(r):
    return r[0]*r[3]-r[1]*r[2]


def pair_test(a, b, X, Y, tight=False):
    # For all relative phases, norm after two diagonal changes <= 1.
    # After common sign conjugation only the second sign need vary.
    check(min(x.l for x in X+Y) > 0)
    for same in (True, False):
        B = list(b) if same else [b[0], -b[1], -b[2], b[3]]
        weights = [x*y for x,y in product(X,Y)]
        tr0 = sum(((x.square()+y.square())/w for x,y,w in zip(a,B,weights)), zero)
        tr1 = two*sum((x*y/w for x,y,w in zip(a,B,weights)), zero)
        check((tr0+tr1.absolute()).u < 2)
        g, h = det(a), det(B)
        k = det([x+y for x,y in zip(a,B)])-g-h
        z = weights[0]*weights[3]
        # det(I - T*T) as a quadratic in cosine.
        d0 = one-tr0+((g-h).square()+k.square())/z
        d1 = two*k*(g+h)/z-tr1
        d2 = I(4)*g*h/z
        if tight and same:
            # The exact root at +1 is proved by the row and column sums.
            residual = d0+d1+d2
            check(residual.l <= 0 <= residual.u and residual.absolute().u < F(1,10**45))
            check(d2.u < 0 and (d0-d1+d2).l > 0)
        else:
            # Endpoints and, when inside, the stationary point.
            check((d0+d2-d1.absolute()).l > 0)
            if d2.u > 0 and d1.absolute().l <= 2*d2.u:
                check(d2.l > 0 and (I(4)*d0*d2-d1.square()).l > 0)


def tight_pair(rows):
    # Sectors 2 and 3 at h=1/25. The two reference coefficients
    # have opposite signs in a common real maximizing pattern.
    a,b = row(rows[2],1),row(rows[3],-1,-one)
    p,q,r,s = [x+y for x,y in zip(a,b)]
    X,Y = (p-q,r-s),(p+r,-q-s)
    pair_test(a,b,X,Y,True)
    return sum(X,zero)


def bound(rows):
    # (i, j, weight i, weight j, row mass, column mass, cap)
    data = [(1,2,"1",".5",".3952271",".8592015","1.124699"),
            (2,3,".2","1",".0663860",".3585116",".404761"),
            (2,4,".25","1",".0764702",".1886706",".349272"),
            (2,5,".05","1",".0577675",".1316320",".087375")]
    cost = zero
    used = [zero]*6
    for i,j,a,b,x,y,m in data:
        a,b,x,y,m = map(I,(a,b,x,y,m))
        pair_test(row(rows[i],1,a),row(rows[j],1,b),
                  (x*m,(one-x)*m),(y*m,(one-y)*m))
        used[i] += a
        used[j] += b
        cost += m
    check(all(t.l == t.u == 1 for t in used[1:]))
    return cost


def filtered(r, fraction):
    L,M,J,H = r
    def term(v,sign):
        a,b,c,d = [p.root() for p in v]
        return (L*a*c+sign*M*b*d).absolute()+(J*b*c-sign*H*a*d).absolute()
    return term(fraction,one)+term([one-z for z in fraction],-one)


def run(h):
    print("h",h,"cutoff 26")
    v = h*h/2
    exp_lo = sum((-v)**n/factorial(n) for n in range(46))
    decay = I(exp_lo,exp_lo+v**46/factorial(46))
    N = 26
    w = [v**n/factorial(n) for n in range(N+1)]
    K = [((n-v)**2-n)/v for n in range(N+1)]
    tail = eta*(two-decay*I(sum(w[n]*(1+K[n]**2/2) for n in range(N))))/I(4)
    check(tail.l >= 0 and tail.u < F(1,10**27))
    extra = I(0,tail.u)
    rows, quantum = [None],[zero]
    opposite = same = filt = zero
    frac = list(map(I,(".568",".08356",".24625",".06958")))
    for s in range(1,N+1):
        t = s-1
        L = decay*I(w[s]*w[t]).root()
        x,y = K[s],K[t]
        M,J,H = L*I(x*y/2),L*I(x)/rt,L*I(y)/rt
        rows.append((L,M,J,H))
        A,B = 1+x*x/2,1+y*y/2
        c,d = abs(2-A),abs(2-B)
        if 2*abs(x*y) >= c*d:
            q = L*I(2*A*B).root()
        else:
            q = L*(I(A*B)+rt*I(abs(x)*d+abs(y)*c)).root()
        quantum.append(q)
        same += (L+M).absolute()+(J-H).absolute()
        opposite += (L-M).absolute()+(J+H).absolute()
        filt += filtered(rows[-1],frac)
    Q = half+scale*sum(quantum,zero)+extra
    old = half+scale*same+extra
    opp = half+scale*opposite+extra
    mix = half+scale*filt+extra
    five = half+scale*sum(quantum[:6],zero)
    if h == F(1,25):
        cap = half+scale*(tight_pair(rows)+quantum[1]+sum(quantum[4:],zero))+extra
        check((cap-opp).absolute().u < F(1,10**25))
        lower = opp
    else:
        cap = half+scale*(bound(rows)+sum(quantum[6:],zero))+extra
        check(mix.l > opp.u and cap.l > mix.u)
        lower = mix
    check(opp.l > old.u and five.l > cap.u)
    for name,a in (("independent flags",old),("opposite",opp),("filtered",mix),
                   ("classical attainable",lower),("classical ceiling bound",cap),
                   ("quantum",Q),("five active",five),("eight active",half+scale*sum(quantum[:9],zero)),
                   ("guaranteed gap",Q-cap),("five over bound",five-cap)):
        print(name,a)
    if h == F(4,5):
        check((Q-cap).l > F(".00388") and (five-cap).l > F(".0022"))
        n,err,cal = 2000000,F(".0012"),F(".0004")
        margin = half+scale*sum(quantum[:9],zero)-cap-I(2*(err+cal))
        check(margin.l > F(".00068"))
        expn = 2*n*err**2
        fail = 2/sum(expn**i/factorial(i) for i in range(29))
        check(fail < F(".0064"))
        print("incidents",n,"sampling failure ceiling",I(fail))
        print("eight after allowances",margin)


for step in (F(1,25), F(4,5)):
    run(step)
print("PASS")
