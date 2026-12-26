"""Deterministic outward bounds for REMNANT.md. No inputs or writes."""

from fractions import Fraction as F
from math import factorial, isqrt


def check(test):
    if not test:
        raise ArithmeticError("remnant audit failed")


class I:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)
        check(self.lo <= self.hi)

    def __add__(self, other):
        return I(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return I(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        terms = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(terms), max(terms))

    def __truediv__(self, other):
        check(other.lo > 0)
        return self * I(1 / other.hi, 1 / other.lo)

    def root(self):
        check(self.lo >= 0)
        unit = 10**70
        a, b = [isqrt(x * unit**2 // 1) for x in (self.lo, self.hi)]
        return I(F(a, unit), F(b + 1, unit))

    def __str__(self):
        digits = 14
        unit = 10**digits
        a, b = self.lo * unit // 1, -(-self.hi * unit // 1)
        check(0 <= a <= b < unit)
        return f"[0.{a:0{digits}d}, 0.{b:0{digits}d}]"


ZERO, ONE, HALF = I(0), I(1), I(F(1, 2))
RT = I(2).root()


def audit(h, right):
    print(f"h={h}, eta=4/5, sum through final number 34")
    t = h**2 / 2
    check(0 < t <= F(8, 25))
    lower = sum((-t)**m / factorial(m) for m in range(52))
    decay = I(lower, lower + t**52 / factorial(52))
    check(decay.lo > 0)
    total = ZERO
    xs, ys, odd = [], [], []
    retained = four = unblocked = lost = pure_x = pure_y = ZERO
    for m in range(35):
        # Squares of |A|, |C|, |b| from the three input columns,
        # stripping the common exp(-t) from squared amplitudes.
        w = t**m / factorial(m)
        k = ((m - t)**2 - m) / t
        rr = I(w * (1 + k**2 / 2))
        xx = rr * HALF + I(w*k) / RT
        yy = rr * HALF - I(w*k) / RT
        z = I(w * (m - t)**2 / t)
        back = odd[m - 2] if m >= 2 else ZERO
        xs.append(xx)
        ys.append(yy)
        odd.append(z)
        total += rr + z + back
        q = (rr * (z + back)).root()
        retained += q
        four += (rr * (z + back) + I(4) * (xx * yy * z * back).root()).root()
        lost += (rr * z).root()
        pure_x += (xx * z).root()
        pure_y += (yy * z).root()
        if m >= 3:
            check((z * rr).hi < ((z + back) * xx).lo)
            check((z * rr).hi < ((z + back) * yy).lo)
            unblocked += q
    tail = (I(4) - decay * total).hi
    check(0 <= tail < F(1, 10**35))
    # Common multiplier eta/(4 sqrt(2)). The norm bound for all
    # omitted gains, even the exhausted clock, is less than tail.
    scale = decay / (I(5) * RT)
    extra = I(0, tail)
    q_full = retained * scale + extra
    q_four = four * scale + extra
    q_lost = lost * scale + extra
    c_lost = (pure_x * pure_x + pure_y * pure_y).root() * scale + extra
    # For 0 and 1 the odd remnant arm is absent. At 2 the P cap
    # binds on the bracket. Larger m have neither cap active.
    left = F(1, 100)
    x = sum(((xs[m] * odd[m]).root() for m in (0, 1)), ZERO)
    y = sum(((ys[m] * odd[m]).root() for m in (0, 1, 2)), ZERO)
    a, b, c = xs[2].root(), odd[2], odd[0]
    check((I(1-right) * b * (xs[2] + ys[2])).lo > ((b + c) * ys[2]).hi)

    def objective(s):
        return x * I(s).root() + y * I(1-s).root() + a * (b * I(s) + c).root() + unblocked

    def derivative(s):
        return HALF * (x / I(s).root() - y / I(1-s).root() + a * b / (b * I(s) + c).root())

    check(derivative(left).lo > 0 and derivative(right).hi < 0)
    for _ in range(90):
        mid = (left + right) / 2
        slope = derivative(mid)
        if slope.lo > 0:
            left = mid
        else:
            check(slope.hi < 0)
            right = mid
    # A concave support bounds the full maximum and the midpoint
    # itself is feasible with every larger count assigned fair guesses.
    midpoint = (left + right) / 2
    support = derivative(midpoint)
    error = I(0, max(abs(support.lo), abs(support.hi)))
    c_full = (objective(midpoint) + error) * scale + extra
    print("retained classical optimum s", I(left, right))
    for name, q, cl in (("retained k=2", q_full, c_full), ("retained k=4", q_four, c_full),
                        ("lost", q_lost, c_lost),
                        ("exhausted", RT * q_lost, RT * c_lost)):
        check(q.lo > cl.hi)
        print(name, "quantum", HALF + q, "classical k=4", HALF + cl, "gap", q - cl)
    check(q_four.lo > q_full.hi and q_full.lo > q_lost.hi and c_full.lo > c_lost.hi)


if __name__ == "__main__":
    audit(F(1, 25), F(1, 5))
    audit(F(4, 5), F(3, 5))
