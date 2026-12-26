"""Rational one-sided certificates for ASYMMETRY.md. No file input."""
from fractions import Fraction as F
from math import isqrt


def check(test):
    if not test:
        raise ArithmeticError("asymmetry certificate failed")


UNIT = 10**30


def root(x, up=False):
    check(x >= 0)
    return F(isqrt((x * UNIT**2) // 1) + int(up), UNIT)


def display(x, up=False):
    scale = 10**9
    k = -(-x * scale // 1) if up else x * scale // 1
    check(0 <= k < scale)
    return f"0.{k:09d}"


def upper(p, price):
    def L(c, q):
        return (1 - c + root((1+c)**2 - 4*c*q, True)) / 2

    c = price
    check(c > 2 and (c - 1)**2 >= 2)
    q = (c**3 - 2*c**2 + 2*c - 2) / (c * (c - 2) * (3*c - 2))
    check(0 < q < 1)
    return (2 + (c - 1)*3*p + L(c - 2, q) + 2*L(c, (1-q)/2)) / 6


def symmetric_pair(p, u, q, w, z):
    v = (3*p - u) / 2
    check(0 <= v <= u <= 1 and all(0 <= a <= 1 for a in (q, w, z)))
    y = root(1 - w*w)
    full1 = (root((1-u)*(1-q)) + root(u*q))**2
    full23 = (root(1-v) * (root(q)*w + y) + root(v*(1-q)))**2
    low = (1-u)*(1-z*z) + (1-v)*(z*w + y)**2
    return (full1 + full23 + low + u) / 6


def helstrom(p):
    lo, hi = F(0), F(1)
    for _ in range(100):
        mid = (lo + hi) / 2
        if (1-mid)**2 * (1+mid) > (1-3*p)**2:
            lo = mid
        else:
            hi = mid
    return (4 + (1+lo)*root(lo)) / 6


print("p    equal ceiling    binary pair    reflected pair    upper    width")
for line in (
    ".001 .0011122 .34355 .50575 .58639 15.331",
    ".01  .0148465 .39417 .53551 .64067 5.4022",
    ".03  .073272  .58591 .66352 1 3.6967",
    ".05  .130634  .62043 .66772 1 3.2382",
    ".10  .280691  .70446 .67756 1 2.8204",
    ".15  .433849  .77885 .68571 1 2.6496",
    ".20  .587961  .84571 .69260 1 2.5518",
    ".25  .742409  .90698 .69858 1 2.4867",
    ".30  .896961  .96395 .70388 1 2.4394",
):
    p, u, q, w, z, price = map(F, line.split())
    equal = (2 - p + root(2*p*(1-p), True)) / 3
    pair = helstrom(p)
    candidate = symmetric_pair(p, u, q, w, z)
    cap = upper(p, price)
    width = cap - max(pair, candidate)
    check(candidate > equal and 0 <= width < F(".003"))
    print(line.split()[0], display(equal, True), display(pair), display(candidate),
          display(cap, True), display(width, True))
