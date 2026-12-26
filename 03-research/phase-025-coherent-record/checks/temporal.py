"""Deterministic interval audit of temporal coherence signs.
Run python3 -I -S -B -W error checks/temporal.py. No external inputs.

Use the direct trial C in phase-009-information-disturbance/experiments/
plane.txt. The dx,dy,dz rows in order 11,10,01,00 below are lower
endpoints with width 10^-19. PY is "maximum p" there. The numerical
figures also apply to reflected gates under the sign relabeling in
TEMPORAL.md. Input roundoff is propagated without independence assumptions.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt


def need(test):
    if not test:
        raise ArithmeticError("temporal coherence audit failed")


class I:
    def __init__(self, a, b=None):
        self.lo = F(a)
        self.hi = F(a if b is None else b)
        need(self.lo <= self.hi)

    def __add__(self, y):
        return I(self.lo+y.lo, self.hi+y.hi)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self+(-y)

    def __mul__(self, y):
        v = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(v), max(v))

    def __truediv__(self, y):
        need(y.lo > 0)
        return self*I(1/y.hi, 1/y.lo)

    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return I(lo, max(self.lo**2, self.hi**2))

    def root(self):
        unit = 10**36
        need(self.lo >= 0)
        m, n = (isqrt(t*unit**2//1) for t in (self.lo, self.hi))
        return I(F(m, unit), F(n+1, unit))

    def __str__(self):
        base = 10**14

        def fmt(v):
            return ("-" if v < 0 else "")+str(abs(v)//base)+"."+str(abs(v) % base).zfill(14)

        return "["+fmt(self.lo*base//1)+", "+fmt(-(-self.hi*base//1))+"]"


def maximum(values):
    values = list(values)
    return I(max(x.lo for x in values), max(x.hi for x in values))


def raw(n):
    return I(F(n, 10**19), F(n+1, 10**19))


def vec(*xs):
    return [raw(x) for x in xs]


D = vec(-88561920286258049, -226156709486386364, 606943843686258743)
B = vec(-62586309452611549, 1676230018620066468, 841459403260895316)
C = vec(-38847304203272565, -996171316270778892, 613976416481176324)
E = vec(189995533942142161, -453901992862901215, -2062379663428330385)
PY = raw(6676230018620066468)
ZERO, ONE, TWO = I(0), I(1), I(2)
H = [[I(x)/TWO, I(y)/TWO, ZERO] for x, y in product((-1, 1), repeat=2)]


def plus(x, y):
    return [i+j for i, j in zip(x, y)]


def minus(x, y):
    return [i-j for i, j in zip(x, y)]


def scale(c, x):
    return [c*i for i in x]


def dot(x, y):
    return sum((i*j for i, j in zip(x, y)), ZERO)


def cross(x, y):
    return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]


def length2(x):
    return sum((i.square() for i in x), ZERO)


def length(x):
    return length2(x).root()


def prob(x):
    return (ONE+x)/TWO


def classical(words):
    # With all four pairs available the support is centrally symmetric.
    total = [cross(d, h) for d in words[:1] for h in H]
    for d in words[1:]:
        total = [plus(v, cross(d, h)) for v in total for h in H]
    return maximum(length(v) for v in total)


def quantum(words, k):
    # Two opposite pairs suffice to check the binary maximum.
    if k == 2:
        return maximum(sum((length(cross(d, h)) for d in words), ZERO) for h in H[:2])
    if k == 4:
        return sum((maximum(length(cross(d, h)) for h in H) for d in words), ZERO)
    need(k == 3)

    def triangle(d, j):
        # Vertices a, -a and b, using either diagonal as the doubled pair.
        a, b = cross(d, H[j]), cross(d, H[1-j])
        ab = length2(plus(a, b))
        ac = length2(minus(a, b))
        bc = length2(scale(TWO, a))
        sides = ab, ac, bc
        large = maximum(sides)
        slack = sum(sides, ZERO)-TWO*large
        if slack.hi <= 0:
            return large.root()/TWO
        need(slack.lo > 0)
        return (ab*ac*bc).root()/(I(4)*length(cross(a, b)))

    return maximum(sum((triangle(d, j) for d in words), ZERO) for j in range(2))


a = minus(D, E)
u = scale(I(-1), plus(D, E))
ell_y = TWO*PY-ONE+D[1]+E[1]
delta = ell_y.square()-a[1].square()
need(delta.lo > 0)
print("delta", delta)


def ceiling(indices):
    i, j, k, l = indices
    b = plus(plus(cross(D, H[i]), cross(E, H[l])),
             cross(u, scale(ONE/TWO, plus(H[j], H[k]))))
    v = scale(ONE/TWO, minus(H[j], H[k]))
    return length(b)+(delta*length2(v)+length2(cross(a, v))).root()


# Compare every other assignment to the four symmetries of the witness.
winner = {(i, j, 3-j, 3-i) for i in (0, 3) for j in (0, 3)}
table = {s: ceiling(s) for s in product(range(4), repeat=4)}
other = maximum(table[s] for s in table if s not in winner)
class_cap = maximum(table.values())
need(min(table[s].lo for s in winner) > other.hi)
print("other classical upper, success", prob(other))
print("sharp classical cap, success", prob(class_cap))

v = H[3]
w = minus(a, scale(dot(a, v)/length2(v), v))
y0 = plus(scale(delta, w), scale(dot(a, w), a))
y = scale(ONE/dot(y0, w).root(), y0)
optimized = D, scale(ONE/TWO, plus(u, y)), scale(ONE/TWO, minus(u, y)), E
print("split vector", *y)
print("uniform fixed-basis success gap floor", (quantum((D, E), 4)-classical((D, E)))/TWO)
for label, words in (("original C", (D, B, C, E)), ("classical optimizer", optimized)):
    c4 = classical(words)
    q2, q3, q4 = (quantum(words, k) for k in (2, 3, 4))
    print(label)
    print("classical four", prob(c4))
    print("coherent two", prob(q2))
    print("coherent three", prob(q3))
    print("coherent four", prob(q4))
    print("four minus four", (q4-c4)/TWO)
    need(q4.lo > q3.hi and q3.lo > q2.hi and q2.lo > c4.hi)

need(c4.lo <= class_cap.hi and class_cap.lo <= c4.hi)
need(prob(q2).lo-prob(class_cap).hi > F(".00187"))
need(prob(q4).lo-prob(class_cap).hi > F(".00371"))
print("white-noise visibility threshold", class_cap/q4)
