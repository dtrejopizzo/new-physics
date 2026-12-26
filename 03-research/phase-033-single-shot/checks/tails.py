"""Vertical-tail proof supplement. Verify the X column at cosine zeros."""
from fractions import Fraction as F
from math import isqrt

Q = 10**35
# pi from the two arctangents, alternating sums through degree 63
def atan_inv(n):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(32))

PI = int(Q*(16*atan_inv(5)-4*atan_inv(239)))


def cis(x):
    # Reduce by nearest multiples of 2*pi, then use degree 64 Taylor.
    x = (x+PI) % (2*PI)-PI
    r, i = Q, 0
    for k in range(64, 0, -1):
        r, i = Q+(-x*i)//(k*Q), (x*r)//(k*Q)
    return r, i


def mul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d)//Q, (a*d+b*c)//Q


def weight(j, degree):
    # Integrate the j-th cardinal polynomial on [0, degree].
    p = [F(1)]
    for k in range(degree+1):
        if j != k:
            p = [(x-k*y)/(j-k) for x, y in zip([0]+p, p+[0])]
    return sum(c*degree**i/(i+1) for i, c in enumerate(p))


def main():
    degree, panels = 20, 500
    n = degree*panels
    weights = [weight(j, degree) for j in range(degree+1)]
    assert sum(weights) == 1 and sum(map(abs, weights)) < 1000
    assert weights == weights[::-1]
    values = {m: [0, 0] for m in range(-203, 204, 2)}
    for j in range(n+1):
        u = Q//20+2*Q*j//n
        w = weights[j % degree]
        if j % degree == 0 and 0 < j < n:
            w *= 2
        w = int(w*(2*Q)//panels)
        f = cis(PI*(u-21*Q//20)//(2*Q))[0]
        base = mul((w*f//Q, 0), cis(-32*isqrt(Q*u)))
        first = cis(-PI*u//(2*Q))
        step = mul(first, first)
        for sign in (1, -1):
            a, b = first
            c, d = step
            z = mul(base, (a, sign*b))
            for m in range(sign, sign*204, 2*sign):
                row = values[m]
                row[0] += z[0]
                row[1] += z[1]
                z = mul(z, (c, sign*d))
    least, index = min((isqrt(r*r+i*i), m) for m, (r, i) in values.items())
    print('pi scaled', PI)
    print('odd m from -203 to 203 inclusive', len(values))
    print('least computed modulus times 10^12 floored', least*10**12//Q, 'at m', index)
    assert least > Q//10**6


if __name__ == '__main__':
    main()
