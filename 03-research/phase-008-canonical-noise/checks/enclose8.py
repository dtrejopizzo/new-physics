"""CN11. Deterministic outward Taylor integration, no libraries outside Python."""
from fractions import Fraction as F
from math import factorial as fac, comb, isqrt

S = 10**60
ORDER = 8
END = 80
PARTS = 16


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, a, b):
        need(a <= b, "reversed interval")
        self.lo = a
        self.hi = b

    def __add__(self, y):
        return I(self.lo+y.lo, self.hi+y.hi)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-y)

    def __mul__(self, y):
        a, b = self.lo, self.hi
        c, d = y.lo, y.hi
        if a >= 0 and c >= 0:
            return I(a*c//S, -(-b*d//S))
        q = a*c, a*d, b*c, b*d
        return I(min(q)//S, -(-max(q)//S))

    def inv(self):
        need(self.lo > 0, "positive denominator")
        return I(S*S//self.hi, -(-S*S//self.lo))

    def root(self):
        need(self.lo > 0, "positive square root")
        return I(isqrt(self.lo*S), isqrt(self.hi*S)+1)


def point(a, b=1):
    return I(a*S//b, -(-a*S//b))


Z, U = point(0), point(1)


def show(x):
    def decimal(n):
        return "%d.%013d" % divmod(n, 10**13)
    k = S//10**13
    return "["+decimal(x.lo//k)+", "+decimal(-(-x.hi//k))+"]"


def intervals(a, b):
    return I(min(a.lo, b.lo), max(a.hi, b.hi))


# Entry j is the jth derivative divided by j!, evaluated at a point or a cell.
def plus(a, b):
    return [x+y for x,y in zip(a,b)]


def minus(a, b):
    return [x-y for x,y in zip(a,b)]


def mul(a, b):
    return [sum((a[j]*b[i-j] for j in range(i+1)), Z) for i in range(ORDER+1)]


def inv(a):
    z = a[0].inv()
    h = [z]
    for i in range(1, ORDER+1):
        h.append(-z*sum((a[j]*h[i-j] for j in range(1,i+1)), Z))
    return h


def root(a):
    h = [a[0].root()]
    z = (h[0]+h[0]).inv()
    for i in range(1, ORDER+1):
        h.append(z*(a[i]-sum((h[j]*h[i-j] for j in range(1,i)), Z)))
    return h


def scale(a, c):
    return [c*x for x in a]


def polynomial(x, coeffs):
    h = [Z]*(ORDER+1)
    for v in reversed(coeffs):
        h = [j*x+k for j,k in zip(h, [v]+h[:-1])]
    return h


def derivative(coeffs):
    return [v*point(i) for i,v in enumerate(coeffs) if i]


# Given observed y, the base Gaussian conditional seed amplitude has
# squared mean x/2, complex variance 1/2. The counts n=0,1,4,5 have weight 1/4.
P = [sum((F(comb(n,j)**2*fac(n-j), fac(n)*2**n)
          for n in (0,1,4,5) if n>=j), F(0)) for j in range(6)]
need(sum(p*fac(j) for j,p in enumerate(P))==4, "radial normalization")
A = [point(p.numerator, p.denominator) for p in P]
AP = derivative(A)
C = point(1,24).root()*point(1,2)
D = point(1,120).root()*point(1,4)
one = [U]+[Z]*ORDER


def integrands(x, e):
    poly = polynomial(x, A)
    dp = polynomial(x, AP)
    recip = inv(poly)
    X = [x, U]+[Z]*(ORDER-1)
    xx = mul(X,X)
    xxx = mul(X,xx)
    score = minus(dp,poly)
    common = mul(X,mul(score,score))
    exponent = [e*point((-1)**j,4*fac(j)) for j in range(ORDER+1)]
    factor = mul(exponent,recip)
    results = []
    for b in (D,-D):
        # Angular polynomial B=x^2*(a+b*x), avoiding any division by x.
        a = C+point(5)*b
        lin = polynomial(x,[a,b])
        ang = mul(xx, lin)
        deriv = polynomial(x,[Z, point(2)*a, point(3)*b])
        d = mul(ang,recip)
        u = root(minus(one,mul(d,d)))
        h = inv(plus(one,u))
        w = minus(deriv,mul(d,dp))
        radial = mul(mul(X,mul(w,w)),mul(inv(u),h))
        hoop = scale(mul(mul(xxx,mul(lin,lin)),h),point(4))
        results.append(mul(factor,plus(common,plus(radial,hoop))))
    return results


def step():
    # Alternating exponential at half a cell.
    v = F(1,2*PARTS)
    lo = sum((-v)**j/fac(j) for j in range(32))
    hi = lo+v**32/fac(32)
    return I(lo*S//1,-(-hi*S//1))


def integrate():
    exp_left = U
    half_step = step()
    weights = [point(1, PARTS*(j+1)*(2*PARTS)**j) for j in range(ORDER+1)]
    total = [Z,Z]
    for i in range(END*PARTS):
        exp_mid = exp_left*half_step
        exp_right = exp_mid*half_step
        mid = integrands(point(2*i+1,2*PARTS), exp_mid)
        box = integrands(intervals(point(i,PARTS),point(i+1,PARTS)),
                         intervals(exp_left,exp_right))
        for k in range(2):
            for j in range(0,ORDER,2):
                total[k] += mid[k][j]*weights[j]
            total[k] += box[k][ORDER]*weights[ORDER]
        exp_left = exp_right
    tail = sum(p*fac(j)*sum(F(END**i,fac(i)) for i in range(j+1))
               for j,p in enumerate(P))/4
    tailprob = exp_left*point(tail.numerator,tail.denominator)
    extra = (point(8)*tailprob).root()
    print("subintervals",END*PARTS,"order",ORDER,"scale",S)
    print("tail prob <= %d e-60, score tail <= %d e-60" % (tailprob.hi,extra.hi))
    scores = [j+I(0,extra.hi) for j in total]
    risks = [point(2)-point(4,5)*j for j in scores]
    for name,j,r in zip(("++","+-"),scores,risks):
        print(name,"J",show(j),"R",show(r))
        need(0 < r.hi-r.lo < S//10**8, "risk width")
    gap = risks[1]-risks[0]
    print("gap",show(gap))
    need(gap.lo > 0, "strict separation")
    print("PASS")


if __name__ == "__main__":
    integrate()
