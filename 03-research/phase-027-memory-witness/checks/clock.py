"""Independent finite checks for the temporal controls in MOTION and CLOCK."""
from math import sqrt, pi, cos, sin, factorial
from fractions import Fraction as F

mu = 21/20
s2 = 1/3-2/pi**2
n = 8192
mesh = [-1+(2*j+1)/n for j in range(n)]
mass = [2*cos(pi*q/2)**2/n for q in mesh]
def check(z):
    if not z:
        raise ArithmeticError("clock control")

def moment(nodes, weights, k):
    return sum(p*(mu+x)**k for x, p in zip(nodes, weights))

for k in (0, 1, 2):
    e = moment(mesh, mass, k)
    b = moment((-1, 0, 1), (s2/2, 1-s2, s2/2), k)
    check(abs(e-b) < 1e-12)
    print("matched raw moment", k, f"{e:.10f}")
for m in range(9):
    def overlap(q):
        return complex(cos(2*pi*m*q), sin(2*pi*m*q))
    phase = sum(t*overlap(q) for t, q in zip(mass, mesh))
    check(abs(phase-int(m == 0)) < 1e-12)
    check(all(abs(overlap(q)-1) < 1e-12 for q in (-1, 0, 1)))
print("integer delays checked", 8)
print("matched rejection", f"{(1-abs(phase)**2)/2:.10f}")
print("timing bound", f"{pi*sqrt(s2)*20/100000:.10f}")
print("delayed successes", F(5, 6), F(4, 5)*F(5, 6)+F(1, 15))
# Discrete version of the conditional-expectation projection for a matched copy.
weights = [F(1, 8), F(3, 8), F(3, 8), F(1, 8)]
for f in ([-3, -1, 1, 3], [3, -1, -1, 3], [-1, 1, -1, 1]):
    check(sum(a*b for a, b in zip(f, weights)) == 0)
    ratio = F(0)
    for s in range(7):
        pairs = [(f[u], weights[u]*weights[s-u]) for u in range(4) if 0 <= s-u < 4]
        ratio += sum(a*p for a, p in pairs)**2/sum(p for _, p in pairs)
    ratio /= sum(a*a*b for a, b in zip(f, weights))
    check(ratio <= F(1, 2))
    print("conditional projection", f[0], ratio)
# The interlacing digit convolution and the first 50 omitted factorial tails.
for m in range(1, 9):
    even = [sum(((x >> j) & 1)*4**j for j in range(m)) for x in range(2**m)]
    check({2*x-y+max(even) for x in even for y in even} == set(range(4**m)))
    check(factorial(m)*sum(F(1, factorial(j)) for j in range(m+1, m+51)) < F(2, m+1))
print("binary digit pairs at depth 8", 4**8)
