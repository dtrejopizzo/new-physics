"""Direct fermion count and price checks for KNOWN.md. No inputs or files."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def need(test):
    if not test:
        raise ArithmeticError("known alphabet check failed")


def parity(items):
    return (-1)**sum(x > y for j, x in enumerate(items) for y in items[j+1:])


def counts(r, spin, separate):
    """Auxiliary singlet on r levels, spin=r tests an uncovered label.

    The mode key combines port, internal label and orbital. Orbital 0 is
    the target, orbital 1 is any orthogonal packet. All paths mix equally
    for the two orthogonal orbitals. Signs include canonical Fock order.
    """
    n = r + 1
    # Integer coordinates of exp(2 pi i k/n) in basis (1, omega_n).
    roots = {2: ((1, 0), (-1, 0)),
             3: ((1, 0), (0, 1), (-1, -1)),
             4: ((1, 0), (0, 1), (-1, 0), (0, -1))}[n]
    amplitudes = {}
    for aux in permutations(range(r)):
        for out in product(range(n), repeat=n):
            modes = tuple(zip(out, (spin,) + aux, (separate,) + (0,)*r))
            if len(set(modes)) < n:
                continue
            sign = parity(aux)*parity(modes)
            phase = roots[sum(j*y for j, y in enumerate(out)) % n]
            pair = amplitudes.setdefault(tuple(sorted(modes)), [0, 0])
            for i in (0, 1):
                pair[i] += sign*phase[i]
    weights = [0]*n
    for modes, (a, b) in amplitudes.items():
        value = a*a + b*b - (a*b if n == 3 else 0)
        weights[sum(p for p, label, orb in modes) % n] += value
    denominator = factorial(r)*n**n
    need(sum(weights) == denominator)
    return tuple(F(x, denominator) for x in weights)


def output(probs):
    return " ".join(map(str, probs))


for r in (1, 2, 3):
    same = counts(r, 0, 0)
    orthogonal = counts(r, 0, 1)
    for spin in range(r):
        need(same == counts(r, spin, 0))
        need(orthogonal == counts(r, spin, 1))
    need(same == (F(0),) + (F(1, r),)*r)
    need(orthogonal == counts(r, r, 0) == (F(1, r+1),)*(r+1))
    print("references", r, "ports", r+1)
    print("target, covered       ", output(same))
    print("orthogonal or uncovered", output(orthogonal))
    for d in range(max(2, r), 4):
        false = F(d-r, d)*orthogonal[0]
        need(orthogonal[0] - false == F(r, d*(r+1)))
        print("d", d, "random subset, false", false, "gap", orthogonal[0]-false)


# Use pi < 22/7, sigma < .362 and sqrt(3) < 1.733.
timing = 2*F(22, 7)*F(".362")*F("1.733")*F(5, 100000)
err = timing + 4*F(".00004") + F(".00013")
need(err < F(".0005"))
print("effect error below", F(".0005"), "timing below", F(".000198"))
need(timing < F(".000198"))
radius, threshold, trials = F(".036"), F(".780"), 3000000
price = 15*F(".0005")
need(F("1.732051")**2 > 3)
need(F("1.732051") - 1 + price + radius < threshold)
need(F(62, 75) - price - radius > threshold)
exponent = 2*trials*radius**2 / 38**2
need(sum(exponent**k/factorial(k) for k in range(24)) > 200)
print("trials", trials, "threshold", threshold, "radius", radius,
      "each tail below", F(1, 200))
