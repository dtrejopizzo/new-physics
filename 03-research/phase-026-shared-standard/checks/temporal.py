"""Energy conserving temporal test. No file inputs, sampling or fitting.
Run python3 -I -S -B -W error checks/temporal.py. Rational endpoints.
Cosines on a dyadic grid by half angles. See TEMPORAL.md for the analytic
strip bound, classical cubic and finite-bin primitives. Energies above
the Fermi edge are divided by Planck's constant and displayed in GHz.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt


def check(ok):
    if not ok:
        raise ArithmeticError("temporal certificate failed")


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
        unit = 10**40
        a, b = (isqrt(q*unit**2//1) for q in (self.l, self.u))
        return I(F(a, unit), F(b+1, unit))

    def __str__(self):
        def fmt(a):
            return ("-" if a < 0 else "")+str(abs(a)//10**13)+"."+str(abs(a) % 10**13).zfill(13)
        check(self.u-self.l < F(1, 10**14))
        return "["+fmt(self.l*10**13//1)+", "+fmt(-(-self.u*10**13//1))+"]"


zero, one, two = I(0), I(1), I(2)


def arctan_recip(n):
    hi = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(31))
    return I(hi-F(1, 63*n**63), hi)


pi = I(16)*arctan_recip(5)-I(4)*arctan_recip(239)


def prob(s):
    # 1/2 + eta*s/4 with eta=4/5.
    return one/two+s/I(5)


def cubic(x):
    return 3-10*x+8*x*x-4*x*x*x


def continuous_classical():
    l, r = F(0), F(1, 2)
    for _ in range(80):
        m = (l+r)/2
        if cubic(m) > 0:
            l = m
        else:
            r = m
    check(cubic(l) > 0 > cubic(r))
    x = I(l, r)
    s = (one-x.square()).root()
    a = I(4)/(I(3)*pi)
    b = two/pi*((s*(one+x)).square()+(two*s*s*s/I(3)).square()).root()
    print("classical maximizing cosine", x)
    print("A, B", a, b)
    return prob((a.square()+b.square()).root())


def cosine(k, n):
    # cos(2*pi*k/n) on the upper semicircle, n a power of two.
    check(0 <= k <= n//2)
    if k == 0:
        return one
    if k*2 == n:
        return -one
    if k*4 == n:
        return zero
    if k*4 > n:
        return -cosine(n//2-k, n)
    return ((one+cosine(k, n//2))/two).root()


def continuous_quantum():
    n = 256
    d = zero
    for k in range(n):
        x = cosine(min(k, n-k), n)
        d = d+(one+x)*((one+(two*x-one).square().square())/I(8)).root()
    err = F(40, 2**64-1)
    return prob(two*d/I(n)+I(-err, err))


def primitive(k):
    # Integrate on |q| <= k/4, in order m, X, Z.
    x, s = cosine(k, 8), cosine(abs(2-k), 8)
    return (I(F(k, 4))+(s/two+(I(3)*s-I(4)*s*s*s)/I(6))/pi,
            s*(one+x)/pi, two*s*s*s/(I(3)*pi))


def four_bins():
    print("symmetric band pairs, frequency in GHz at T=100 ps")
    points = [primitive(k) for k in range(5)]
    rows = []
    for k in range(4):
        # integer tenths of GHz
        edges = [105-25*(k+1), 105-25*k, 105+25*k, 105+25*(k+1)]
        m, x, z = (b-a for a, b in zip(points[k], points[k+1]))
        check(m.l > 0 and (m.square()-x.square()-z.square()).l > 0)
        print(" ".join(f"{e//10}.{e%10}" for e in edges), "mass X Z", m, x, z)
        rows.append((x, z))
    a = sum((z.absolute() for x, z in rows), zero)
    squares = []
    for signs in product((-1, 1), repeat=4):
        u, v = [sum((I(t)*row[j] for t, row in zip(signs, rows)), zero) for j in range(2)]
        squares.append(u.square()+v.square())
    b2 = I(max(s.l for s in squares), max(s.u for s in squares))
    q = sum(((x.square()+two*z.square()).root() for x, z in rows), zero)
    return prob((a.square()+b2).root()), prob(q)


c = continuous_classical()
q = continuous_quantum()
print("continuous classical", c)
print("continuous coherent", q)
cb, qb = four_bins()
print("four bins classical", cb)
print("four bins coherent", qb)
print("four bins gap", qb-cb)
print("four bins over continuous classical", qb-c)
check(q.l > qb.u and qb.l > c.u and c.l > cb.u)
check(qb.l-c.u > F(".01398"))
n = 200000
eps, bias = F(".004"), F(".0015")
power = 2*n*eps**2
failure = 2/sum(power**k/factorial(k) for k in range(31))
check(failure < F(".0034"))
check(qb.l-c.u > 2*(eps+bias))
print("N", n, "failure upper bound", I(failure))
print("margin after two allowances", qb-c-I(2*(eps+bias)))
