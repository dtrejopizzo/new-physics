"""Outward rational enclosures for NO-TOKEN.md. No files or inputs."""

from fractions import Fraction as F
from math import factorial, isqrt


def root(u):
    """Enclose sqrt of a nonnegative rational to one unit of 10^-46."""
    assert u >= 0
    scale = 10**46
    n = isqrt((u.numerator * scale**2) // u.denominator)
    return F(n, scale), F(n + 1, scale)


def absolute(lo, hi):
    assert lo <= hi
    return max(0, lo, -hi), max(hi, -lo)


def show(label, lo, hi):
    assert 0 < lo <= hi < 1
    scale = 10**12
    a = (lo * scale) // 1
    b = -((-hi * scale) // 1)
    print(f"{label} [0.{a:012d}, 0.{b:012d}]")


def check(h):
    print(f"h={h}, eta=4/5, retained oscillator outputs m=0,...,29")
    t = h**2 / 2
    assert 0 < t < 1
    exp_lo = sum((-t)**k / factorial(k) for k in range(41 + 1))
    exp_hi = exp_lo + t**42 / factorial(42)
    assert 0 < exp_lo <= exp_hi
    # X,Y share exp(-t)/sqrt(2t) and the success gain adds eta/(4sqrt(2)).
    # The combined multiplier is sqrt(2) exp(-t)/(10h).
    r, s = root(F(2))
    lo = r * exp_lo / (10 * h)
    hi = s * exp_hi / (10 * h)
    x0 = x1 = y0 = y1 = z0 = z1 = trace = F(0)
    for m in range(30):
        w = t**m / factorial(m)
        d = (m - t)**2 - m
        trace += w * (1 + (m - t)**2 / t + d**2 / (2 * t**2))
        f = w * abs(m - t)
        xlo, xhi = absolute(r + d / t, s + d / t)
        ylo, yhi = absolute(r - d / t, s - d / t)
        zlo, zhi = root(4 + 2 * (d / t)**2)
        x0, x1 = x0 + f * xlo, x1 + f * xhi
        y0, y1 = y0 + f * ylo, y1 + f * yhi
        z0, z1 = z0 + f * zlo, z1 + f * zhi
        if m == 1:
            # Discard later sectors for both devices in this control only.
            pair = (lo * z0 - hi * root(x1**2 + y1**2)[1],
                    hi * z1 - lo * root(x0**2 + y0**2)[0])
    # Sum of all three column tails bounds the omitted success gain / 0.1.
    tail = (3 - exp_lo * trace) / 10
    assert 0 <= tail < F(1, 10**30)
    qlo, qhi = lo * z0, hi * z1 + tail
    clo, chi = lo * root(x0**2 + y0**2)[0], hi * root(x1**2 + y1**2)[1] + tail
    half = F(1, 2)
    show("rank 2 quantum success (2 labels)", half + qlo, half + qhi)
    show("rank 2 classical success (4 labels)", half + clo, half + chi)
    show("rank 2 gap", qlo - chi, qhi - clo)
    show("rank 2 gap, m>=2 replaced by chance in both", *pair)
    delta = F(1, 4096)
    a = root(1 - delta)
    b = root(delta)
    show("rank 3 lower bound, binary vs four, delta=1/4096",
         qlo - (a[1] + b[1]) * chi, qhi - (a[0] + b[0]) * clo)
    diagonal = t**2 * (1 - t) * (2 - t) / 5
    show("rank 3 diagonal lower bound, four vs four, p1=1/2",
         diagonal * exp_lo**2, diagonal * exp_hi**2)


if __name__ == "__main__":
    for step in (F(1, 25), F(4, 5)):
        check(step)
