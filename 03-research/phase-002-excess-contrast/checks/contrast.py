"""Independent finite checks of the ideal overlaps. Standard library only."""
from cmath import exp
from math import pi


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def packet(t, start, width):
    if t == 0:
        return width
    return exp(-2j*pi*start*t)*(1-exp(-2j*pi*width*t))/(2j*pi*t)


def integrals(n, density, direct):
    norms = [0., 0.]
    amps = [0j]*4
    for m in range(n*density):
        u = (m+0.5)/density
        if direct:
            z = [exp(-2j*pi*(1+j/n)*u)/n for j in range(n)]
            a = sum(z[::2])-sum(z[1::2])
            b = sum(z[:n//2])-sum(z[n//2:])
        else:
            r = exp(-2j*pi*u/n)
            base = exp(-2j*pi*u)/n
            a = base*(1-r**n)/(1+r)
            b = base*(1-r**(n//2))**2/(1-r)
        moving = packet(u-n/2, 1, 1)
        fixed = packet(u, 1, .5)-packet(u, 1.5, .5)
        for k, g in enumerate((a, b)):
            norms[k] += abs(g)**2/density
            amps[k] += g.conjugate()*moving/density
            amps[k+2] += g.conjugate()*fixed/density
    require(max(abs(v-1) for v in norms) < 1e-10, norms)
    require(all(abs(v)**2 <= 1+1e-10 for v in amps), amps)
    return amps


if __name__ == "__main__":
    print("N   moving_A  moving_B  fixed_A   fixed_B   mixed_gap_ceiling")
    for width in (16, 32, 64, 128):
        a1 = integrals(width, 64, True)
        a2 = integrals(width, 128, False)
        error = max(abs(x-y) for x, y in zip(a1, a2))
        require(error < 2e-5, (width, error))
        print(f"{width:3}", *(f"{abs(z)**2:.7f}" for z in a2), f"{1/width:.7f}")
