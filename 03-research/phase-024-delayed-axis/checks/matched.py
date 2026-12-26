"""Matched tridiagonal reference test, n_signal=1, D=2, equiprobable axes.
Run python3 -I -S -B -W error checks/matched.py. No file inputs or fitting.

With x=h^2/2 use q_n=exp(x) f_n^2, including q_0=x. All q_n are rational.
Sum central indices 0,...,32 (total excitation 1,...,33). The sector at
zero carries no sign. Cauchy bounds the omitted contribution to either
C or J by sum_{n>=32} q_n, bounded by a geometric series. Every square
root uses integer rounding down and one upward grid step. The Taylor
sum for exp(-x) of degree 40 is an upper bound, degree 41 a lower bound.
"""

from fractions import Fraction as F
from math import factorial, isqrt


N = 32
UNIT = 10**55
ETA = F(4, 5)
HALF = F(1, 2)


def check(condition):
    if not condition:
        raise ArithmeticError("matched reference certificate failed")


def point(v):
    return v, v


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def times(a, b):
    check(0 <= a[0] <= a[1] and 0 <= b[0] <= b[1])
    return a[0]*b[0], a[1]*b[1]


def root(v):
    check(v >= 0)
    m = isqrt(v*UNIT**2//1)
    return F(m, UNIT), F(m+1, UNIT)


def out(label, bounds, digits=15):
    base = 10**digits

    def decimal(n):
        return ("-" if n < 0 else "")+str(abs(n)//base)+"."+str(abs(n) % base).zfill(digits)

    a, b = bounds
    check(a <= b)
    print(label, "["+decimal(a*base//1)+", "+decimal(-(-b*base//1))+"]")


def case(h, t, tail_limit):
    x = h*h/2
    check(0 < x < 1 and 0 < t < HALF)
    print("h", h, "first t", t)
    q = [(n-x)**2*x**(n-1)/factorial(n) for n in range(N+2)]
    rate = x*(1+1/(N-x))**2/(N+1)
    tail = q[N]/(1-rate)
    check(0 < rate < 1 and 0 < tail < tail_limit)
    print("C and J tails below", "1e-128" if tail_limit == F(1, 10**128) else "2e-48")
    upper = sum((-x)**k/factorial(k) for k in range(41))
    factor = upper-x**41/factorial(41), upper

    def c(b):
        total = point(F(0))
        for n in range(N+1):
            mix = b*q[n+1]+(1-b)*(q[n-1] if n else 0)
            total = add(total, root(q[n]*mix))
        return add(times(factor, total), (F(0), tail))

    # C is strictly concave from the nonconstant sqrt(t) at n=0.
    # Therefore the crossing in (1/2,1) is the unique other crossing.
    target = c(t)
    j = c(F(1))
    lo, hi = HALF, F(1)
    check(c(lo)[0] > target[1] and j[1] < target[0])
    for _ in range(60):
        mid = (lo+hi)/2
        val = c(mid)
        if val[0] > target[1]:
            lo = mid
        else:
            check(val[1] < target[0])
            hi = mid
    check(hi-lo == F(1, 2**61))
    # Recheck the printed decimal bracket itself, including truncation.
    lo = F(lo*10**15//1, 10**15)
    hi = F(-(-hi*10**15//1), 10**15)
    left, right = sub(c(lo), target), sub(c(hi), target)
    check(HALF < lo < hi < 1 and left[0] > 0 > right[1])
    check(max(left[1], -right[0]) < F(1, 10**15))
    out("other t", (lo, hi))
    out("C(left) - C(first)", left, 22)
    out("C(right) - C(first)", right, 22)
    out("J", j)
    out("C common", target)
    out("separate success", add(point(HALF), times(times(point(ETA), target), root(F(1, 8)))))
    out("two-report success", add(point(HALF), times(point(ETA/4), target)))

    def four(b):
        multiplier = add(root(b), root(1-b))
        return add(point(HALF), times(times(point(ETA/4), j), multiplier))

    first = four(t)
    # sqrt(t)+sqrt(1-t) decreases on the second bracket.
    second = four(hi)[0], four(lo)[1]
    diff = sub(second, first)
    out("four-report first", first)
    out("four-report other", second)
    out("other - first", diff)
    return diff


small = case(F(1, 25), F(13, 100), F(1, 10**128))
large = case(F(4, 5), F(1, 50), F(2, 10**48))
check(small[1] < -F(".00071") and large[0] > F(".01952"))

# Two independent samples, unbiased for their respective physical means.
# Hoeffding for their difference: 2 exp(-trials*epsilon**2). Bound exp
# from below by a positive partial sum. Bias to ideal <=.001 per mean.
trials, epsilon, bias = 200000, F(".0075"), F(".001")
power = trials*epsilon**2
failure = 2/sum(power**k/factorial(k) for k in range(41))
radius = epsilon+2*bias
check(failure < F(".000027") and large[0] > 2*radius)
print("incidents per reference", trials, "exponent", power)
out("failure upper bound", point(failure), 10)
out("total half-width", point(radius), 4)
out("worst-case lower endpoint floor at h=4/5", sub(large, point(2*radius)))
