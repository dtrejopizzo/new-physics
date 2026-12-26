"""Exact inequalities for NI plus independent floating-point phase checks."""
from fractions import Fraction as F
from math import pi, sin, cos, sqrt

R, G = 384, 131072
n = 2*R+1


def need(ok):
    if not ok:
        raise ArithmeticError("finite trine")


def certificate():
    upper, lower, a, v = F("1.88"), F(".79"), F("1.572"), F("3.5")
    need(upper**2 > v and lower**2 < F(".63"))
    need(F(".63")**2 < F(".05")*F("7.95") and F("2.05")*F("5.95") < v*v)
    need(32*v+46 <= 158 and (32+8*a)*v < 158)
    need(32*4+2*23 <= 180 and (32+8*a)*4 <= 180)
    b1 = F(".4")*(upper-lower+2*upper)
    b2 = F(".4")*(2/lower+2*a*v*(upper-lower)
                  +upper*(a*a*v*4/F("3.14")+a*v)+2*a*upper*v)
    need(b1 < 2 and b2 < 27)
    d = R-158
    constant = 27+F(7*180,d)+F(3*180**2,d**2)
    need(constant < 35)
    tail = F(32,13)*F(2*35**2,3*d**3)
    need(tail < F(".000175"))
    need(814**4+6*814**2*46+3*46**2+4*814*46+46 < 820**4)
    quad = n*(820*F(22,7)/G)**4/45
    need(quad < F(".000003"))
    total = (5*tail+quad)/6
    need(total < F(".000147") and total+F(".00005") < F(".0002"))
    layers = 2*(2*n)-2+1+4
    need(layers*F(44,7)/200 < 97)
    need(layers*F("0.00000002")+F(".000038") <= F(".0001"))
    top, rad, pi_hi = F("1.44"), F(".23"), F(22, 7)
    need(12/F(".22")+48*top*pi_hi+16*top**3*pi_hi**2
         +4*(top**3+rad**3)*pi_hi**2 < 900)
    need(F(900, 32**3) < F(".028"))
    first = F(".5")-F("1.5")*F(".028")-F(".708")*F(".0035")
    need(first > F(".17")*F("1.733")*(F("1.5")+F("1.416")*F(".028")))
    need(F(".000147")+4*pi_hi*F("2.22")*35/(6*227**2) < F(".0034"))
    print("n", n, "half-circle intervals", G, "layers", layers)
    print("outward ceilings: tail2 < 0.000175, matrix < 0.000003")
    print("TV4 < 0.000147 ideal, < 0.0002 with 0.0001 conditional TV")


def fft(values, sign):
    # Unnormalized radix-two transform. Caller supplies the measure factors.
    length = len(values)
    j = 0
    for i in range(1, length):
        bit = length >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j |= bit
        if i < j:
            values[i], values[j] = values[j], values[i]
    half = 1
    while half < length:
        roots = [complex(cos(pi*k/half), sign*sin(pi*k/half)) for k in range(half)]
        for start in range(0, length, 2*half):
            for k, root in enumerate(roots):
                i = start+k
                a, b = values[i], root*values[i+half]
                values[i], values[i+half] = a+b, a-b
        half *= 2


def held(spatial, count):
    def angle(u):
        return -32*sqrt(u) if spatial else 2*pi*u

    def cis(t):
        return complex(cos(t), sin(t))

    def spectral(u):
        return cos(pi*(u-1.05)/2)*(1+(1-1j)*cis(angle(u))/2)

    # Direct energy integration, no sampled site transform.
    mass, exact = 0., 0j
    for k in range(count):
        u = .05+(2*k+1)/count
        weight = 2*abs(spectral(u))**2/count
        mass += weight
        exact += weight*cis(angle(u))
    exact /= mass

    wave = [0j]*count
    for k in range(count//2):
        p = 2*pi*k/count
        u = 4*(1-cos(p))
        if .05 <= u <= 2.05:
            wave[k] = sqrt(8*pi*sin(p)/mass)*spectral(u)*cis(32*u)/count
    fft(wave, 1)
    kept = sum(abs(wave[k])**2 for k in range(-R, R+1))
    padded = [0j]*(2*G)
    for k in range(-R, R+1):
        padded[k] = wave[k]
    fft(padded, -1)
    moment, via_grid = 0j, 0.
    for k, value in enumerate(padded):
        p = pi*k/G
        prob = (4 if k & 1 else 2)*abs(value)**2/(6*G)
        via_grid += prob
        moment += prob*cis(angle(4*(1-cos(p))))
    need(abs(kept-via_grid) < 2e-11 and abs(1-kept) < .000175)
    actual, ideal = [], []
    for j in range(3):
        root = cis(-2*pi*j/3)
        actual.append((kept+(moment*root).real)/3+(1-kept if j == 0 else 0))
        ideal.append((1+(exact*root).real)/3)
    need(min(actual)>0 and abs(sum(actual)-1) < 1e-12)
    need(sum(abs(x-y) for x,y in zip(ideal,actual))/4 < .000147)
    return actual, ideal


certificate()
for spatial in (False, True):
    old, _ = held(spatial, 32768)
    new, ideal = held(spatial, 65536)
    need(max(abs(a-b) for a,b in zip(old,new)) < 2.e-7)
    print("spatial" if spatial else "temporal", "conditional r0 r1 r2")
    for name, values in (("ideal",ideal),("finite",new)):
        print(name, *(format(p, ".8f") for p in values))
