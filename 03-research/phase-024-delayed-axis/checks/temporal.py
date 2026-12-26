"""DT4. Standalone rational audit. Run with python3 -I -S -B.

Input intervals copied from phase-009-information-disturbance/experiments/
plane.txt, C block, columns dx,dy for 11 and 00, then "maximum p".
The last number equals (1+c_y+norm(ell_y))/2 there. This is the direct
frame. For the priced reflected frame negate the Y decisions only.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def need(test):
    if not test:
        raise ArithmeticError("temporal record audit failed")


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def scale(x, t):
    return mul(x, (t, t))


def root(x):
    need(x[0] >= 0)
    unit = 10**24
    a, b = (isqrt(q*unit**2//1) for q in x)
    return F(a, unit), F(b+1, unit)


def hull(a, b):
    return F(a), F(b)


def fmt(x):
    def dec(n):
        need(n >= 0)
        return str(n//10**14)+"."+str(n % 10**14).zfill(14)
    return "["+dec(x[0]*10**14//1)+", "+dec(-(-x[1]*10**14//1))+"]"


ZERO = (F(0), F(0))
ONE = (F(1), F(1))
D = (hull("-.0088561920286258049", "-.0088561920286258048"),
     hull("-.0226156709486386364", "-.0226156709486386363"))
E = (hull(".0189995533942142161", ".0189995533942142162"),
     hull("-.0453901992862901215", "-.0453901992862901214"))
PY = hull(".6676230018620066468", ".6676230018620066469")
A = [add(d, scale(e, -1)) for d, e in zip(D, E)]
U = [scale(add(d, e), -1) for d, e in zip(D, E)]
C = [add(scale(d, -1), scale(e, 1 if i == 0 else -1))
     for i, (d, e) in enumerate(zip(D, E))]
LY = add(add(scale(PY, 2), scale(ONE, -1)), scale(C[1], -1))
DELTA = add(mul(LY, LY), scale(mul(A[1], A[1]), -1))
need(DELTA[0] > 0)
print("delta", fmt(DELTA))


def success(weight, signs):
    shift = ONE
    dot = ZERO
    square = 0
    for i, p in enumerate(weight):
        j, r, s, l = (z[i] for z in signs)
        shift = add(shift, scale(D[i], p*j))
        shift = add(shift, scale(E[i], p*l))
        shift = add(shift, scale(U[i], p*(r+s)/2))
        t = p*(r-s)/2
        square += t*t
        dot = add(dot, scale(A[i], t))
    return scale(add(shift, root(add(scale(DELTA, square), mul(dot, dot)))), F(1, 2))


def table(px):
    weight = px, 1-px
    prior = ZERO
    for i, p in enumerate(weight):
        length = root(add(DELTA, mul(A[i], A[i])))
        need(length[0] > max(abs(q) for q in U[i]))
        prior = add(prior, scale(add(ONE, add(C[i], length)), p/2))
    pairs = list(product((-1, 1), repeat=2))
    rows = []
    for signs in product(pairs, repeat=4):
        if signs[1] <= signs[2]:  # exchange of the two counters
            rows.append((success(weight, signs), len(set(signs)), signs))
    print("X prior", px, "separate", fmt(prior))
    previous = None
    outputs = []
    for k in (2, 3, 4):
        feasible = sorted((v, z) for v, n, z in rows if n <= k)
        val, z = feasible[-1]
        need(val[0] > max(v[1] for v, _ in feasible[:-1]))
        labels = " ".join("".join("+" if i > 0 else "-" for i in pair) for pair in z)
        print("k", k, fmt(val), "direct", labels)
        if previous is not None and val != previous:
            print("increment", fmt(add(val, scale(previous, -1))))
        outputs.append(val)
        previous = val
    print("delay loss", fmt(add(prior, scale(outputs[-1], -1))))
    return outputs


equal = table(F(1, 2))
need(equal[1] == equal[2])
skew = table(F(4, 5))
need(skew[2][0]-skew[1][1] > F(".00328"))
# DT3. Phase 004 certificate.txt line 1 and above C value at Y.
d = hull(".3779954864742815199", ".3779954864742815200")
eta = F(4, 5)
gain = 2*PY[0]-1-eta*d[1]
constant = (1-eta)/eta
gap = gain*constant/(1/d[0]+constant)
need(gap > F(".0028"))
print("gap factor above .0028", fmt((gap, gap)))


def divide(x, y):
    need(y[0] > 0)
    return mul(x, (1/y[1], 1/y[0]))


def length(x, y):
    square = add(mul(x, x), mul(y, y))
    dot = add(mul(A[0], x), mul(A[1], y))
    return root(add(mul(DELTA, square), mul(dot, dot)))


def dual(px, split_y):
    # Singleton block. Active pair (+,-),(-,+) or (+,+),(-,+).
    py = 1-px
    x = scale(ONE, px)
    y = scale(ONE, -py) if split_y else ZERO
    norm = length(x, y)
    val = add(mul(x, U[0]), mul(y, U[1]))
    need(norm[0] > max(abs(t) for t in val))
    ratio = divide(val, norm)
    zx = mul(x, ratio)
    zy = mul(y, ratio) if split_y else scale(ONE, py)
    gamma = norm if split_y else add(norm, scale(U[1], py))
    for i in (-1, 1):
        j = i if split_y else -1
        dist = length(add(scale(ONE, i*px), scale(zx, -1)),
                      add(scale(ONE, j*py), scale(zy, -1)))
        margin = add(add(gamma, scale(U[0], -i*px)), scale(U[1], -j*py))
        slack = add(margin, scale(dist, -1))
        if split_y and i == 1:
            need(slack[1] < -F(".031"))
            print("dual violation", px, i, j, fmt(scale(slack, -1)))
        else:
            need(slack[0] > F(".0019"))
            print("dual slack", px, i, j, fmt(slack))


dual(F(1, 2), True)
dual(F(4, 5), False)
