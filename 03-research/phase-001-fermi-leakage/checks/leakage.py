"""Finite consistency checks. No files, network, random numbers or dependencies."""
import cmath
from fractions import Fraction as F
from math import comb, factorial, fsum, pi, prod, sin, sqrt


def require(test, detail):
    if not test:
        raise ArithmeticError(detail)


def chebyshev(k, x):
    a, b = F(1), x
    for _ in range(k):
        a, b = b, 2*x*b - a
    return a


def polynomial_checks():
    cases = 0
    for w in range(2, 19):
        for k in range(1, w):
            b = [comb(i, k)*comb(w-1-i+k, k) for i in range(w+k)]
            q = b
            for _ in range(k):
                q = [y-x for x, y in zip(q, q[1:])]
            require(len(q) == w, (w, k))
            for r in range(k):
                require(sum(z*j**r for j, z in enumerate(q)) == 0, (w, k, r))
            norm = sum(z*z for z in q)
            require(norm == comb(2*k, k)*comb(w+k, 2*k+1), (w, k, norm))
            for a in (F(1), F(7, 3), F(29)):
                direct = sum(z/(a+j) for j, z in enumerate(q))
                shifted = sum(factorial(k)*b[m+k]/prod(a+m+i for i in range(k+1))
                              for m in range(w-k))
                require(direct == shifted and direct > 0, (w, k, a))
                den = chebyshev(k, 1+2*a/w)
                require(den >= 1+2*k*k*a/w, (k, a))
                residual = [chebyshev(k, 1-F(2*j, w))/den for j in range(w)]
                require(max(map(abs, residual)) <= 1/den, (k, w))
                require(sum(z*u/(a+j) for j, (z, u) in enumerate(zip(q, residual)))
                        == direct, (w, k, a, direct))
                cases += 1
    print("exact grid: widths 2..18, 153 polynomials, %d resolvent tests passed" % cases)


def amplitudes(n, name):
    if name == "isolated":
        return [1.]
    if name == "block":
        return [s/sqrt(n) for s in ([1]*(n//2) + [-1]*(n//2))]
    return [(-1)**j/sqrt(n) for j in range(n)]


def time_checks():
    n, cells = 16, 8192
    count = 0
    for name in ("isolated", "block", "alternating"):
        c = amplitudes(n, name)
        for duration in (0.5, 3.):
            dt = duration/cells
            times = [(r+0.5)*dt for r in range(cells)]
            gate = [sum(v*cmath.exp(-2j*pi*(n+j)*t/duration)
                        for j, v in enumerate(c))/sqrt(duration) for t in times]
            for x in (0.25, 3.75, 17.5, -n):
                nu = -x/duration
                direct = dt*sum(y*cmath.exp(2j*pi*nu*t) for t, y in zip(times, gate))
                expected = (c[0] if x == -n else
                            (1-cmath.exp(-2j*pi*x))/(2j*pi) *
                            fsum(v/(n+j+x) for j, v in enumerate(c)))
                err = abs(direct/sqrt(duration) - expected)
                require(err < 1e-5, (name, duration, x, err))
                count += 1
    print("time integral: %d complex amplitudes passed (absolute tolerance 1e-5)" % count)


def frequency_checks():
    print("N pattern      Simpson8   Simpson16   lower      upper     tail_bound")
    for n in (16, 32, 64):
        end = 128*n
        for name in ("block", "alternating"):
            c = amplitudes(n, name)

            def square(x):
                return (fsum(z/(n+x+j) for j, z in enumerate(c))/pi)**2

            def simpson(panels):
                # Integer-period endpoints give zero exactly.
                weights = [(4 if i % 2 else 2)*sin(pi*i/panels)**2/(3*panels)
                           for i in range(1, panels)]
                return fsum(weight*square(t+i/panels) for t in range(end)
                            for i, weight in enumerate(weights, 1))

            lo = fsum(square(i) for i in range(1, end+1))/2
            hi = fsum(square(i) for i in range(end))/2
            tail = n*(n-1)**2/(3*pi*pi*(n+end)**3)
            coarse, fine = simpson(8), simpson(16)
            require(abs(coarse-fine) < 3e-8, (name, n, coarse, fine))
            for value in (coarse, fine):
                require(lo-1e-12 <= value <= hi+1e-12, (name, n, value, lo, hi))
                if name == "block":
                    require(value+tail+1e-7 >= 1/(2592*pi*pi), (name, n))
                else:
                    require(value <= 1/(12*pi*pi*n*n)+1e-7, (name, n))
            print(f"{n} {name:11} {coarse:.4e} {fine:.4e} {lo:.4e} {hi+tail:.4e} {tail:.3e}")


if __name__ == "__main__":
    polynomial_checks()
    time_checks()
    frequency_checks()
