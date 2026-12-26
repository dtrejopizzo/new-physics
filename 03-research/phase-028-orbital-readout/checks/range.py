"""Finite-range orbital comparison, GM1-GM4. Exact rational inequalities.
No input files, fitted constants or sampled wave numbers. NIST CODATA 2022
central electron mass, exact SI h and e, and illustrative fixed 0.067 ratio.
Run python3 -I -S -B -W error checks/range.py from the phase directory.
"""
from fractions import Fraction as F
from math import isqrt


def check(v):
    if not v:
        raise ArithmeticError("range certificate failed")


Q = 10**24


def down(x):
    return F(x*Q//1, Q)


def up(x):
    return -down(-x)


def decimal(x, high=False):
    check(x >= 0)
    scale = 10**10
    v = -(-x*scale//1) if high else x*scale//1
    return f"{v//scale}.{v%scale:010}"


def show(name, low, high):
    check(low <= high)
    print(name, "["+decimal(low)+", "+decimal(high, True)+"]")


def root(x, high=False):
    return F(isqrt(x*Q**2//1)+int(high), Q)


def exp_pos(x):
    # Terms through 40. Each subsequent ratio is at most x/41.
    check(0 <= x <= 6)
    t = y = F(1)
    for n in range(1, 41):
        t *= x/n
        y += t
    return down(y), up(y+t*x/(41-x))


def tanh_lower(x):
    e = exp_pos(2*x)[0]
    return (e-1)/(e+1)


# 3.14159265358979 < pi < 3.14159265358980 via Machin.
def atan_recip(n):
    y = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(21))
    return y-F(1,43*n**43), y


p, q = F("3.14159265358979"), F("3.14159265358980")
a0, a1 = atan_recip(5)
b0, b1 = atan_recip(239)
check(p < 16*a0-4*b1 < 16*a1-4*b0 < q)
m = F(".067")*F("9.1093837139e-31")
h, e, T = F("6.62607015e-34"), F("1.602176634e-19"), F("1e-10")
# Inverse nanometres, then energy in meV.
c = 2*m/(h*T)
factor = F("1e-9")
k0, k1 = 2*p*root(c)*factor, 2*q*root(c, True)*factor
lo, hi = F(".05"), F("2.05")
K0 = k0*(root(hi)-root(lo, True))/2
K1 = k1*(root(hi, True)-root(lo))/2
show("carrier scale nm^-1", k0, k1)
show("maximum relative k nm^-1", K0, K1)


def physical(radius, height, low, high, b):
    a = radius*factor
    v0 = 1000*(h/(2*q*a))**2/(m*e)
    v1 = 1000*(h/(2*p*a))**2/(m*e)
    check(low < height/v1 < height/v0 < high)
    check(radius*K1 < b)
    print("radius nm", radius, "height meV", height)
    show("energy unit meV", v0, v1)
    show("dimensionless height", height/v1, height/v0)
    show("maximum b", radius*K0, radius*K1)


# Square barrier bounds cover every relative wave number in the band.
b = F(".052")
physical(10, F("12.2"), F("1.02")**2, F("1.05")**2, b)
z0, z1 = F("1.018"), F("1.05")
check(z0*z0 < F("1.02")**2-b*b)
check(1/(z0*tanh_lower(z0)) < F("1.29"))
check(tanh_lower(z1)/z1 > F(".74"))
check(F(".74")-b*b*F(".74")**3/3 > F(".71"))
square = F(".29")*b

# Smooth barrier envelopes. On every cell W-b^2 lies between c0,c1.
b = F(".042")
low, high = F(".96"), F("1.02")
physical(8, F("17.6"), low, high, b)
D, n = F("2.4"), 96
d = D/n
l = F(0)
r = None
for j in range(n):
    c0 = down(low/exp_pos(((j+1)*d)**2)[1]-b*b)
    c1 = up(high/exp_pos((j*d)**2)[0])
    check(0 < c0 <= c1 and c1*d*d < 1)
    # Lower ratio for odd solution, upper for even.
    # d*(1-c*d^2/3) <= tanh(sqrt(c)*d)/sqrt(c) <= d.
    l = down((l+d*(1-c1*d*d/3))/(1+c1*d*l))
    if r is None:
        r = up(1/(c0*d*(1-c0*d*d/3)))
    else:
        r = up((r+d)/(1+c0*d*(1-c0*d*d/3)*r))
    check(0 < l <= r)
show("ratio bounds at D", l, r)
tail = high/exp_pos(D*D)[0]*(r*r/(2*D)+2*r/(2*D)**2+2/(2*D)**3)
print("tail coefficient <=", decimal(tail, True))
negative, positive = D-l+b*b*l**3/3+tail, r-D
print("negative and positive slopes <=", decimal(negative, True), decimal(positive, True))
check(max(negative, positive) < F(".357"))
smooth = F(".357")*b

# Common error model, after a scalar arm phase error of 0.001 rad.
timing = q*root(F(1,3)-2/(q*q), True)*F("20e-15")/T
check(timing < F(".00023"))
print("reference timing error <=", decimal(timing, True))
for kind, phase in (("square", square), ("smooth", smooth)):
    port = (phase+F(".0005"))**2
    total = port+timing
    check(total < F(".00048"))
    print(kind, "port error <=", decimal(port, True), "total <=", decimal(total, True))
print("PASS")
