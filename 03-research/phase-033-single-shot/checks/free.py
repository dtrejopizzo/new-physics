"""Disjoint Fourier windows. Fixed-point primitives from 032 marginals.py."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("Fourier comparison failed")


Q = 10**32
PI = 314159265358979323846264338327950


def atan_recip(n):
    r = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(26))
    return r, r+F(1, 53*n**53)


a, b = atan_recip(5)
c, d = atan_recip(239)
check(PI-1 < Q*(16*a-4*d) < Q*(16*b-4*c) < PI+1)


def sq(x):
    return isqrt(x*Q)


def cis(x):
    # Reduce to [-pi,pi] then alternate real and imaginary terms.
    x = (x+PI) % (2*PI)-PI
    t = r = Q
    s = 0
    for k in range(1, 57):
        t = t*x//(Q*k)
        if k % 4 == 0:
            r += t
        elif k % 4 == 1:
            s += t
        elif k % 4 == 2:
            r -= t
        else:
            s -= t
    return r, s


def weights(n):
    # Integral means of interpolating cardinal functions.
    weights = []
    for j in range(n+1):
        a = [F(1)]
        for i in range(n+1):
            if i != j:
                b = [F(0)]*(len(a)+1)
                for k, z in enumerate(a):
                    b[k] -= z*i/(j-i)
                    b[k+1] += z/(j-i)
                a = b
        weights.append(sum(z*n**k/(k+1) for k,z in enumerate(a)))
    check(sum(weights) == 1 and sum(map(abs, weights)) < 100)
    return weights


def rule(n, panels, lo, hi):
    w = weights(n)
    for j in range(n*panels+1):
        weight = w[j % n]
        if j == n*panels:
            weight = w[n]
        elif j and j % n == 0:
            weight += w[n]
        yield lo+(hi-lo)*j//(n*panels), (hi-lo)*weight//panels


def window(space, label, left, right):
    # Amplitudes without 1/sqrt(2 pi). Linear progression of Fourier arguments.
    count = 10*(right-left)+1
    real = [0]*count
    imag = [0]*count
    for k, w in rule(14, 128, sq(Q//20), sq(41*Q//20)):
        u = k*k//Q
        f = cis(PI*(u-105*Q//100)//(2*Q))[0]
        a = f*(sq(2*k) if space else 2*k)//Q
        y = k if space else -u
        phase = (0, 2*PI*u//Q, -32*k)[label]
        r, s = cis(phase+y*left)
        c, d = cis(y//10)
        amp = a*w//Q
        for i in range(count):
            real[i] += amp*r
            imag[i] += amp*s
            r, s = (r*c-s*d)//Q, (r*d+s*c)//Q
    total = sum(w*(real[i]**2+imag[i]**2) for i, (_, w) in
                enumerate(rule(10, right-left, left*Q, right*Q)))
    return F(total, 2*PI*Q**4)


inner = 2*10**6*F(factorial(14),14**15)*F(1,4)**15
outer = 100*F(2**11,3*11*10**11)
print("inner and outer remainders below 1e-8 and 1e-7")
check(inner < F('1e-8') and outer < F('1e-7'))
for space, windows in enumerate((((-7, 3), (3, 17), (-72, -7)),
                                 ((-6, 16), (-26, -6), (16, 48)))):
    probs = [window(space, i, *pair) for i, pair in enumerate(windows)]
    print(("time", "position")[space], windows)
    for prob in probs:
        print("window mass x 10^9, floored", prob*10**9//1)
    p = sum(probs)/3-F('0.0002')
    print("p floor x 10^6", p*10**6//1)
    print("visibility ceiling x 10^6", -((-1-isqrt(3*Q*Q)-Q)*10**6//(Q*(1+3*p))))
