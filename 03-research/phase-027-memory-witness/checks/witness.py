"""Finite matrix controls for YD, YQ and YT. No input files or random draws."""
from cmath import exp
from math import sqrt, sin, pi, cos, log
from decimal import Decimal as D, getcontext
from fractions import Fraction as F

getcontext().prec = 52


def agree(x, y):
    if not (abs(x-y) < 2e-12):
        raise ArithmeticError((x, y))


def phase(x, row, n):
    return exp(2j*pi*x*row/n)


def receiver(name, n, states, ref, sign, target):
    # Explicit Fourier code and effects. Charge windows, reused rows, trine seed.
    d = len(ref) - 1
    agree(sum(p for p, _ in states), 1)
    agree(sum(ref[j][j] for j in range(d+1)), 1)
    basis = [(j, m) for j, (_, rows) in enumerate(states) for m in rows]
    trials = [0j]*n
    mass = [0j]*n
    for s in range(len(states)+d):
        indices = [(j, m) for j, m in basis if 0 <= s-j <= d]
        if len(set(m for j, m in indices)) != len(indices):
            raise ArithmeticError("window collision")

        def z(j, k):
            if j == k or sign >= 0:
                return 1
            return -.5 if len(indices) == 3 else -1

        for j, m in indices:
            for k, l in indices:
                effects = [phase(y, m-l, n)*z(j, k)/n for y in range(n)]
                agree(sum(effects), int((j, m) == (k, l)))
                for x in range(n):
                    a = sqrt(states[k][0]/len(states[k][1])) * phase(x, l, n)
                    b = sqrt(states[j][0]/len(states[j][1])) * phase(x, m, n)
                    rho_kj = a*b.conjugate()*ref[s-k][s-j]
                    trials[x] += effects[x]*rho_kj
                    mass[x] += sum(effects)*rho_kj
    for t, m in zip(trials, mass):
        agree(m, 1)
        agree(t, target)
    print(name, f"{sum(trials).real/n:.12f}")


for n in range(2, 11):
    for d in range(1, n):
        r = d/n
        for j in range(101):
            b = min(j/100, 1-r)
            lam = 1-2*r+sqrt(r*(1-r))*(1-2*b)/sqrt(b*(1-b)) if 0 < b < 1-r else 0
            vec = [sqrt((1-b)/d) if k < d else sqrt(b/(n-d)) for k in range(n)]
            ok = abs(sum(vec)/sqrt(n))**2
            agree(ok, (sqrt((1-b)*r)+sqrt(b*(1-r)))**2)
            agree(sum(q*q for q in vec[d:]), b)
            if b > 0:
                agree(ok-lam*b, (1-lam+sqrt((1-lam)**2+4*r*lam))/2)
print("Fourier rank-budget tests", 45*101)
print("one-percent ceiling", f"{(sqrt(.99*2/3)+sqrt(.01/3))**2:.12f}")
for sign in (1, -1):
    ref = [[1/3 if a == b else sign/6 for b in range(3)] for a in range(3)]
    receiver("positive" if sign > 0 else "negative", 3,
             [(1/3, [j]) for j in range(3)], ref, sign, 14/27 if sign > 0 else 25/54)
receiver("reused rows", 3, [(.25, [0, 1]), (.25, [2]), (.25, [0, 1]), (.25, [2])],
         [[.5, .5], [.5, .5]], 1, (.5+sqrt(2)/4))
for d in (0, 1, 2, 5, 20):
    amp = [sqrt(2/(d+2))*sin(pi*(i+1)/(d+2)) for i in range(d+1)]
    receiver("ladder-"+str(d), 3, [(.9, [0, 1]), (.1, [2])],
             [[a*b for b in amp] for a in amp], 1, (1.9+2*sqrt(.18)*cos(pi/(d+2)))/3)

# Direct interval margins with exact rational decision inputs.
a, cut, m = F(1, 2000), F(77, 100), 10**6
lower = F(4, 5)*F(19, 20)+F(1, 15)-9*a
if not (F(1, 2)*2 == 1 and F(1, 3)*18/2 == F(1, 6)*18 == 3):
    raise ArithmeticError("weights")
bound = F(3256, 100000)
if not ((cut-9*a-bound+1)**2 > 3 and lower-cut > bound):
    raise ArithmeticError("margins")
# Show exp(2 n bound^2/20^2) > 200 with a positive Taylor partial sum.
arg = 2*m*bound**2/400
v = F(1)
for j in range(30, 0, -1):
    v = 1+arg*v/j
if not v > 200:
    raise ArithmeticError("confidence")
print("null mean", f"{D(3).sqrt()-1+D(9)/2000:.12f}")
print("radius", f"{20*sqrt(log(200)/(2*m)):.12f}")
print("threshold", f"{float(cut):.12f}")
print("alternative mean", f"{float(lower):.12f}")
print("Taylor lower bound exceeds 200", v > 200)
