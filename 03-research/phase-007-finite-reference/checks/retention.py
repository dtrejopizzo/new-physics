"""Finite witness for FQ12. Rational arithmetic, deterministic, no I/O except stdout."""
from fractions import Fraction as F
from math import isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("retention certificate")


def display(pair):
    a, b = pair
    require(0 <= a <= b <= 1 and b - a < F(1, 10**13))
    def fmt(x):
        return "%d.%014d" % divmod(x, 10**14)
    return "[" + fmt(a*10**14//1) + ", " + fmt(-(-b*10**14//1)) + "]"


def arctan(n):
    x = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(22))
    return x, x + F(1, 45*n**45)


a, b = arctan(5)
l, h = arctan(239)
cs = F(27, 8)/(16*b-4*l)**2, F(27, 8)/(16*a-4*h)**2
eta = r = F(4, 5)
crit = [eta/(1+(1-eta)*c) for c in reversed(cs)]
base = [eta*c/(1+c) for c in cs]
require(F(74,100) < crit[0] < crit[1] < r)
print("critical r (theta=1)", display(crit))
print("aligned untagged minimum", display(base))
N = 80
ratio = F(5, 6)
edge = ratio**N/(1+2*sum(ratio**i for i in range(1, N+1)))
q = ((1-ratio)/(1+ratio))**2
Q = (1-edge)*q + edge
B2 = (1-q)*(1-edge)**2
scale = 10**24
v = isqrt(B2*scale**2//1)
V = F(v, scale), F(v+1, scale)
require(V[0]**2 <= B2 < V[1]**2 < 1-Q)
print("d", 2*N+1, "r", r, "q", q, "outer weight", display((edge, edge)))
print("full Q", display((Q, Q)), "V", display(V))


def score(t, theta):
    H = (1-edge)*(1-q)*t/(1-q+q*t)
    z = eta*(1-r*H-(1-r)*t) + theta*(1-eta)*r*Q
    xy = [eta*c*(r*H+(1-r)*B2*t) for c in cs]
    return z, xy


lo, hi = F(0), F(1)
for _ in range(60):
    t = (lo+hi)/2
    z, xy = score(t, 1)
    if z > xy[1]:
        lo = t
    elif z < xy[0]:
        hi = t
    else:
        raise ArithmeticError("insufficient pi precision")
t = (lo+hi)/2
z, xy = score(t, 1)
require(z > base[1] and xy[0] > base[1] and abs(z-xy[0]) < F(1,10**17))
print("chosen t", t, display((t, t)))
print("Jz", display((z, z)), "Jperp", display(xy))
no, _ = score(t, 0)
_, off = score(F(1,2), 1)
require(no < base[0] and off[1] < base[0])
print("same t, theta=0 Jz", display((no, no)))
print("t=1/2, theta=1 Jperp", display(off))
keep, free, pulse = (F(x) for x in ("0.6648688616805381734",
                                     "0.6687342123686308999",
                                     "0.6676230018620066468"))
err = F(1, 10**19)
half = F(1, 2)
target = (keep+free)/2
p = [half+x*(b-half) for x, b in zip(V, (pulse, pulse+err))]
require(p[0] > target+err)
print("C pulse", display(p), "half target", display((target, target+err)))
print("PASS finite witness, both tasks and controls")
