"""Phase 021 FS3-FS5. Deterministic rational inequalities for the
spatial calibration test. The only external interval used is a widening
of the phase 020 MX6 spatial yield. No runtime files or random samples.
"""
from fractions import Fraction as F
from math import isqrt


def require(test):
    if not test:
        raise ArithmeticError("failed bound")


def enclose_sqrt(x):
    unit = 10**18
    a = isqrt((x.numerator * unit**2) // x.denominator)
    return F(a, unit), F(a + 1, unit)


def enclose_exp(x):
    # Positive rational x. The omitted ratios after term 41 are at most x/42.
    require(0 <= x < 42)
    term = total = F(1)
    for k in range(1, 41):
        term *= x / k
        total += term
    return total, total + term * x / 41 / (1 - x / 42)


def bounds(name, lo, hi):
    require(0 <= lo <= hi)
    grid = 10**10

    def decimal(a):
        return f"{a // grid}.{a % grid:010d}"

    print(name, "[" + decimal(lo * grid // 1) + ", " + decimal(-(-hi * grid // 1)) + "]")


def main():
    t, tmax = F(447814, 10**6), F(447815, 10**6)
    v = F(133, 1000)
    S = F(1, 100000)
    root = enclose_sqrt(S)[1]
    reduction = (32 * root + 54 * S) / 11
    require(reduction < F(1, 100))
    bounds("reference coefficient", 11 / (tmax * v**2), 11 / (t * v**2))
    bounds("relative gain ceiling", 0, reduction)
    delta = enclose_sqrt(S / 2)[1] + S / 24
    robust = (2 * enclose_sqrt(2 * S * (128 + 192 * delta))[1] + 54 * S + 3 * delta) / 11
    require(robust < F(1, 100))
    bounds("relative gain ceiling without exact code marginals", 0, robust)

    ideal = 1 / enclose_exp(t * S * 1100000)[0]
    require(ideal < F(1, 100))
    bounds("false acceptance ideal", 0, ideal)

    noise = F(1, 10**8)
    n = 3000000
    H0, H1 = n * 12 * noise, n * (t * S - 12 * noise)
    # Counting half of the summed marginal errors needs double the trials.
    require(H0 == (2 * n) * 12 * noise / 2)
    require(H1 == (2 * n) * (t * S / 2 - 12 * noise / 2))
    require(H0 < 4 and H1 > 3)
    reject = enclose_exp(4 - H0)[1] * (H0 / 4)**4
    accept = (H1 / 3)**3 / enclose_exp(H1 - 3)[0]
    k = F(7, 2)
    reject_marginal = enclose_exp(k - H0)[1] * enclose_sqrt((H0 / k)**7)[1]
    require(max(reject, reject_marginal, accept) < F(1, 100))
    bounds("null upper on mean count", H0, H0)
    bounds("alternative lower on mean count", H1, H1)
    bounds("false rejection with drift allowance", 0, reject)
    bounds("false rejection from marginal counts", 0, reject_marginal)
    bounds("false acceptance with drift allowance", 0, accept)

    rotation = F(1, 160)
    x = 2 * rotation
    a, b = enclose_sqrt(F(3))
    c0 = 1 - x**2 / 2
    s0 = x - x**3 / 6
    lo = (a * c0 + s0) / 2
    hi = (b * (c0 + x**4 / 24) + s0 + x**5 / 120) / 2

    def gain(y):
        return 1 - (3 + 6 / y**2) / 11

    require(gain(lo) > F(1, 100))
    bounds("rotated relative gain", gain(lo), gain(hi))

    # One-trial affinity >= 1 - x. The N-fold affinity is at least
    # exp(-N*x/(1-x)), also with adaptation to classical histories.
    for efficiency, limit in ((tmax, 730000), (F(4, 5), 400000)):
        x = efficiency * rotation**2 / 8
        rho = 1 / enclose_exp(limit * x / (1 - x))[1]
        require(rho > F(1, 5))
        bounds(f"affinity after {limit} trials", rho, 1)
    print("PASS")


if __name__ == "__main__":
    main()
