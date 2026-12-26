"""Checks for GL6 and a small finite collision using only the Python library."""
import math
from fractions import Fraction as R
from math import acos, sin, cos, sqrt, pi


def require(value):
    if not value:
        raise ArithmeticError("finite control failed")


# Conservative rational bounds on constants. pi < 22/7 and sqrt(2) < 1.415.
M, U = 120000, 2000
upper = R(1415, 1000)
require(upper**2 > 2)
bound = ((1+upper)*112*R(22, 7)**2/(2*(M+2)) + 8*upper/U)**2/2
require(bound < R(141, 10**6))
print("dark bound below", "0.000141")
print("unrounded estimate", "%.12f" % (.5*((1+sqrt(2))*112*pi*pi/(2*(M+2))+8*sqrt(2)/U)**2))
e0 = 6.62607015e-34/1e-10
length = e0*1e-10/(2*pi*sqrt(2*.067*9.1093837139e-31*2*e0))
print("spacing nm", "%.7f" % (length*1e9))
print("length mm", "%.7f" % (length*2000*M))
print("hopping and interaction meV", "%.7f %.7f" % (2*e0/1.602176634e-22, U*e0/1.602176634e-22))
print("slowest transit ns", "%.7f" % (2*M*.1/(2*pi*sqrt(.05*7.95))))
# Pressure lambda=3, trial weights (1/2,2/5,1/10) and increments +2,-30,-30.
a = R(1, 2000)
q0 = R(141, 10**6)
thr = R(78, 100)
tail = R(27, 1000)
require(R(2, 5)*30/4 == R(1, 10)*30 == 3)
require((thr+1-tail-15*a)**2 > 3)
alt = R(62, 75)-15*a-12*q0
require(alt-thr > tail)
term = 1
for k in range(25, 0, -1):
    term = 1 + term*(2*4000000*tail**2/32**2)/k
require(term > 200)
print("statistic means", "%.10f %.10f" % (sqrt(3)-1+float(15*a), float(alt)))
print("tail radius", "%.10f" % (32*sqrt(math.log(200)/8e6)))


def legendre(n):
    """Gauss rule rescaled to the unit interval."""
    rule = []
    for j in range(1, n+1):
        z = cos(pi*(j-.25)/(n+.5))
        for _ in range(12):
            a, b = 1., z
            for i in range(2, n+1):
                a, b = b, ((2*i-1)*z*b-(i-1)*a)/i
            slope = n*(z*b-a)/(z*z-1)
            dz = b/slope
            z -= dz
            if abs(dz) < 3.e-16:
                break
        require(abs(dz) < 1.e-14)
        rule.append(((1+z)/2, 1/((1-z*z)*slope*slope)))
    require(abs(sum(w for x, w in rule)-1)<1.e-13)
    return rule


def solve(rows):
    n = len(rows)
    for j in range(n):
        pivot = max(range(j, n), key=lambda i: abs(rows[i][j]))
        rows[j], rows[pivot] = rows[pivot], rows[j]
        top = rows[j]
        require(abs(top[j]) > 1.e-11)
        for i in range(j+1, n):
            line = rows[i]
            scale = line[j]/top[j]
            for k in range(j+1, n+1):
                line[k] -= scale*top[k]
    v = [0j]*n
    for i in reversed(range(n)):
        v[i] = (rows[i][-1]-sum(rows[i][k]*v[k] for k in range(i+1, n)))/rows[i][i]
    return v


def shell(E, rule, degree, strength):
    # Cosine moments for open and closed parts of the resolvent.
    c = 1-E/8
    s = sqrt(1-c*c)
    gram = [0j]*(2*degree+1)
    rhs = [0.]*(degree+1)
    hi = min(2.05, E-.05)
    lo = E-hi
    width = acos(1-hi/4)-acos(1-lo/4)
    mass = 0.
    for x, weight in rule:
        for scale, side in ((s, 1j), (c, 1)):
            y = scale*sin(pi*x/2)
            t = (2*math.asin(y) if side == 1j else 2*acos(y))
            val = side*weight/(8*sqrt(1-y*y))
            for n in range(len(gram)):
                gram[n] += val*cos(n*t)
        # Independent K integral over only the support of the target.
        K = width*x
        q = acos(c/cos(K/2))
        p, r = q+K/2, q-K/2

        def packet(p):
            return sqrt(8*pi*sin(p))*cos(pi*(4*(1-cos(p))-1.05)/2)

        f = packet(p)*packet(r)/sqrt(2)
        factor = weight*width/(8*pi*cos(K/2)*sin(q))
        mass += factor*f*f
        for n in range(degree+1):
            rhs[n] += factor*f*cos(n*K)
    gram[0] += 1/strength
    mat = [[(gram[i+j]+gram[abs(i-j)])/2 for j in range(degree+1)]
           for i in range(degree+1)]
    v = solve([line+[1j*f] for line, f in zip(mat, rhs)])
    require(max(abs(sum(a*z for a, z in zip(line, v))-1j*f)
                for line, f in zip(mat, rhs)) < 2.e-12)
    overlap = sum(z.real*f for z, f in zip(v, rhs))
    norm2 = sum((v[i].conjugate()*v[j]).real*mat[i][j].imag
                for i in range(len(v)) for j in range(len(v)))
    require(abs(overlap-norm2)<2.e-12 and norm2 <= mass+1.e-10)
    return mass/pi, (mass-2*overlap+norm2)/(2*pi)


def exercise(n, degree, strength):
    # E in (.1,2.1) and (2.1,4.1). The support limits change at 2.1.
    mesh = legendre(n)
    quad = legendre(3*n)
    norm = dark = 0.
    for left in (.1, 2.1):
        for x, w in mesh:
            m, d = shell(left+2*x, quad, degree, strength)
            norm += 2*w*m
            dark += 2*w*d
    require(abs(norm-1)<1.e-8)
    return norm, dark


print("sample M U norm coarse fine")
for degree, strength in ((0, 200), (2, 200), (6, 200), (12, 200),
                         (24, 200), (40, 200), (40, 2000)):
    low = exercise(36, degree, strength)
    full = exercise(54, degree, strength)
    require(abs(low[1]-full[1])<2.e-8)
    print(degree, strength, "%.10f %.10f %.10f" % (full[0], low[1], full[1]))
