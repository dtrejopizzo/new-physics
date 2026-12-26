"""Direct finite-reference tests. No imports from the analytic optimizers."""
from cmath import exp
from math import cos, pi, sin, sqrt

ETA = 4 / 5
C = 27 / (8 * pi**2)
CENTRE = (0, 0, 0)
INPUTS = [CENTRE] + [tuple(sign * int(i == j) for i in range(3))
                     for j in range(3) for sign in (1, -1)]
ERRORS = {}


def close(key, x, y):
    err = abs(x - y)
    if not err < 1e-9:
        raise ArithmeticError((key, x, y, err))
    ERRORS[key] = max(err, ERRORS.get(key, 0.0))


def positive(key, x):
    close(key, min(0.0, x), 0.0)


def law(ps, mass=1.0):
    close("mass", sum(ps), mass)
    positive("negative", min(ps))
    return ps


def token(d, kind):
    if kind in ("uniform", "sine"):
        v = [exp(0.13j * k**2) * (1 / sqrt(d) if kind == "uniform" else
             sqrt(2 / (d + 1)) * sin(pi * (k + 1) / (d + 1))) for k in range(d)]
        return [[x * y.conjugate() for y in v] for x in v]
    v = [0, 1, 0, 0, 0] if kind == "A" else [0.5, 0.5, 0, 0.5, -0.5]
    return [[(int(i == j) + (i == 2) * v[j] + (j == 2) * v[i]) / 5
             for j in range(d)] for i in range(d)]


def edge(r, n):
    return r[n][n-1] if 0 < n < len(r) else 0


def population(r, n):
    return r[n][n].real if 0 <= n < len(r) else 0.0


def sector_law(r):
    for n in range(len(r) + 1):
        p, q = population(r, n), population(r, n-1)
        t = (p + q) / 2
        if t > 0:
            yield t, (p - q) / (2*t), abs(edge(r, n)) / t


def twirl(r, xyz):
    """Average the full joint density, extract each surviving two-rail block."""
    x, y, z = xyz
    rho = [[(1+z)/2, (x-1j*y)/2], [(x+1j*y)/2, (1-z)/2]]
    d = len(r)
    phases = [2j*pi*k/(2*d+1) for k in range(2*d+1)]
    data = {}
    for i in range(2):
        for k in range(d):
            for j in range(2):
                for l in range(d):
                    a = rho[i][j] * r[k][l]
                    m = sum(a * exp((i+k)*u) * exp(-(j+l)*u)
                            for u in phases) / len(phases)
                    close("twirl", m, a if i+k == j+l else 0)
                    data[i, k, j, l] = m
    out = []
    for n in range(d+1):
        p = data.get((0, n, 0, n), 0).real
        q = data.get((1, n-1, 1, n-1), 0).real
        e = edge(r, n)
        j = data.get((0, n, 1, n-1), 0) * (e.conjugate()/abs(e) if e else 1)
        close("decoder", p, rho[0][0] * population(r, n))
        close("decoder", q, rho[1][1] * population(r, n-1))
        close("decoder", j, rho[0][1] * abs(e))
        positive("sector", min(p, q, p*q-abs(j)**2))
        out.append((p, q, j))
    law([p+q for p, q, j in out])
    close("decoder", sum(j for p, q, j in out),
          rho[0][1] * sum(abs(edge(r, n)) for n in range(1, d)))
    return out


def simpson(f, n, start=0, stop=1):
    h = (stop - start) / n
    return (f(start) + f(stop) + sum((4 if k % 2 else 2) * f(start+h*k)
                                     for k in range(1, n))) * h / 3


def aperture(n):
    def si(x):
        return simpson(lambda s: sin(x*s)/s if s else x, n)

    def sinc(x):
        return sin(pi*x)/(pi*x) if x else 1

    def b(s, j):
        y = 2*s-1
        return exp(-1j*pi*21*y/20) * (sinc(y-j/2)+sinc(y+j/2))

    # Sum/difference rotation reverses the off-diagonal sign of the sea.
    a = 2*(si(2*pi)+2*si(pi))/(3*pi*pi)
    sea = (0.5, 0.5, -1j*a)
    gates = [[simpson(lambda s: (sin(pi*s)+sign*sin(2*pi*s))*b(s, j), n)
              for j in (1, 3)] for sign in (1, -1)]
    return sea, gates


def components(state):
    """Weighted rank-one decomposition of the unnormalized branch."""
    p, q, j = state
    if p:
        yield sqrt(p), j.conjugate()/sqrt(p)
        q -= abs(j)**2 / p
    positive("sector", q)
    if q > 0:
        yield 0, sqrt(q)


def words(state, sea, gates):
    p, q, j = state
    a, b, h = sea
    (r, s), (u, v) = gates
    mass = p + q
    ps = [0.0]*4
    for x, y in components(state):
        w = abs(x)**2 + abs(y)**2
        e, f = (r*x+s*y)/sqrt(w), (u*x+v*y)/sqrt(w)
        m, n = ETA*(a+abs(e)**2), ETA*(b+abs(f)**2)
        both = m*n - ETA**2 * abs(h+e*f.conjugate())**2
        for i, prob in enumerate(law([both, m-both, n-both, 1-m-n+both])):
            ps[i] += w*prob
    # Independent affine expression via the full excess covariance.
    def excess(x, y, c, d):
        return (x*p+y*j.conjugate())*c.conjugate()+(x*j+y*q)*d.conjugate()
    l = excess(r, s, r, s).real
    k = excess(u, v, u, v).real
    t = excess(r, s, u, v)
    both = ETA**2 * (mass*(a*b-abs(h)**2)+a*k+b*l-2*(h.conjugate()*t).real)
    m, n = ETA*(mass*a+l), ETA*(mass*b+k)
    for actual, expected in zip(ps, [both, m-both, n-both, mass-m-n+both]):
        close("affine", actual, expected)
    if mass:
        bad = ETA**2 * ((mass*a+l)*(mass*b+k)-abs(mass*h+t)**2)/mass
        close("wick_gap", bad-ps[0], ETA**2 * abs(r*v-s*u)**2
              * (p*q-abs(j)**2) / mass)
    return law(ps, mass)


def mix(rows):
    return [sum(col) for col in zip(*rows)]


def records(rows):
    full = [p for row in rows for p in row]
    erased = mix(rows)
    half = [p/2 for p in full+erased]
    # The final coordinate is 00 for a gate pair, erasure for a modular shot.
    miss = [p for row in rows for p in row[:-1]] + [erased[-1]]
    return [law(x) for x in (full, erased, half, miss)]


def success(a, b):
    return 0.5*sum(max(x, y) for x, y in zip(a, b))


def temporal(r, blocks, sea, gates, ideal, visibility):
    readings = []
    for sectors in blocks:
        rows = [words(s, sea, gates) for s in sectors]
        readings.append(rows)
        for state in sectors:
            close("no_sea", words(state, (0, 0, 0), gates)[0], 0)
        for x, y in zip(mix(rows), words(mix(sectors), sea, gates)):
            close("erasure", x, y)
    plus, minus = readings[3], readings[4]
    for n, (a, b) in enumerate(zip(plus, minus)):
        for i in range(4):
            close("difference", a[i]-b[i], abs(edge(r, n))*(ideal[0][i]-ideal[1][i]))
    scores = [success(a, b) for a, b in zip(records(plus), records(minus))]
    for score in scores:
        close("temporal", score, 0.5+visibility*(success(*ideal)-0.5))
    return scores[0]


def modular(state, a):
    p, q, j = state
    left, right = sqrt((1+a)/2), sqrt((1-a)/2)
    row = []
    for f, g in [(left, right), (right, -left)]:
        def density(phi):
            return ETA * (p*f*f + q*g*g + 2*f*g*(j*exp(1j*phi)).real)/(2*pi)
        for k in range(3):
            row.append(simpson(density, 256, (2*k-1)*pi/3, (2*k+1)*pi/3))
    return law(row + [(1-ETA)*(p+q)], p+q)


def matrices(blocks, a):
    distribution = []
    for sectors in blocks:
        rows = [modular(s, a) for s in sectors]
        distribution.append(records(rows))
    for laws in zip(*distribution):
        jac = [[(b-c)/2 for b, c in zip(laws[2*i+1], laws[2*i+2])] for i in range(3)]
        fisher = [[sum(x*y/p for x, y, p in zip(dx, dy, laws[0]) if p > 0)
                   for dy in jac] for dx in jac]
        diagonal = [fisher[i][i] for i in range(3)]
        for x in range(3):
            for y in range(3):
                if x != y:
                    close("offdiag", fisher[x][y], 0)
        # A full-rank law must invert the actual antipodes.
        if min(diagonal) > 1e-9:
            for cond, xyz in zip(laws, INPUTS):
                for k in range(3):
                    value = sum(p*d/q for p, d, q in zip(cond, jac[k], laws[0]) if q > 0)
                    close("inverse", value/diagonal[k], xyz[k])
        # Gershgorin lower bound and coordinate Rayleigh upper bound.
        lower = min(2*fisher[i][i]-sum(map(abs, fisher[i])) for i in range(3))
        yield diagonal, lower


def theory(sectors, a):
    xy, z = 0.0, 0.0
    for t, x, v in sectors:
        z += (1-ETA)*t*x*x
        for u in (a, -a):
            w = ETA*t/(2*(1+x*u))
            xy += w*C*v*v*(1-u*u)
            z += w*(x+u)**2
    return xy, xy, z


def spatial(blocks, sectors, q, visibility, a):
    full = theory(sectors, a)
    erased = theory([(1, 0, visibility)], a)
    half = tuple((x+y)/2 for x, y in zip(full, erased))
    miss = full[0], full[1], full[2]-(1-ETA)*q
    values = []
    for (got, lower), ref in zip(matrices(blocks, a), (full, erased, half, miss)):
        for x, y in zip(got, ref):
            close("fisher", x, y)
        close("eigen_lower", lower, min(ref))
        close("eigen_upper", min(got), min(ref))
        values.append(min(got))
    return values


def run(d, kind, sea, gates, ideal):
    r = token(d, kind)
    sectors = list(sector_law(r))
    q = sum(t*x*x for t, x, v in sectors)
    visibility = sum(t*v for t, x, v in sectors)
    m = sum(t*v*v for t, x, v in sectors)
    if kind in ("A", "B"):
        for k in range(5):
            close("harmonics", sum(r[i][i+k] for i in range(5-k)), (1, .2, 0, 0, 0)[k])
        close("mixed", q, .2)
        close("mixed", m, .2 if kind == "A" else .1)
        target = ETA*C*m
    else:
        close("pure", m, 1-q)
        close("pure", visibility, 1-1/d if kind == "uniform" else cos(pi/(d+1)))
        target = min(ETA*C*(1-q), C/(1+C)*(ETA+(1-ETA)*q))
    blocks = [twirl(r, xyz) for xyz in INPUTS]
    score = temporal(r, blocks, sea, gates, ideal, visibility)
    low, high = 0.0, 1.0
    if ETA*C*m > q:
        for _ in range(70):
            a = (low+high)/2
            xy, _, z = theory(sectors, a)
            if xy > z:
                low = a
            else:
                high = a
    erased_a2 = C*visibility**2/(1+C*visibility**2)
    full, fixed, half, miss = spatial(blocks, sectors, q, visibility, low)
    erased = spatial(blocks, sectors, q, visibility, sqrt(erased_a2))[1]
    close("tagged_opt", full, target)
    close("erased_opt", erased, ETA*erased_a2)
    positive("data_processing", full - max(half, miss, fixed))
    print(kind, d, *(f"{x:.10f}" for x in
          (visibility, q, m, score, low, full, fixed, half, miss, erased)))


def main():
    coarse, short = aperture(512)
    sea, gates = aperture(1024)
    for old, new in zip(coarse+tuple(short[0]+short[1]), sea+tuple(gates[0]+gates[1])):
        close("resolution", old, new)
    ideal = [words((0.5, 0.5, y*0.5j), sea, gates) for y in (-1, 1)]
    close("phase005", success(*ideal), .5537260142)
    det = gates[0][0]*gates[1][1]-gates[0][1]*gates[1][0]
    print("eta=4/5. Order 11,10,01,00. Real sum/difference of sines 1,2.")
    for tag, ps in zip(("+y", "-y", "mixed"), ideal+[words((.5,.5,0), sea, gates)]):
        print(tag, *(f"{p:.10f}" for p in ps))
    print(f"mixed Wick excess {ETA**2*abs(det)**2/4:.10f}")
    print("kind d V Q M temporal a_tag tag fixed_erase half miss_erase optimized_erase")
    for d in (1, 2, 3, 4, 5, 8):
        for kind in ("uniform", "sine"):
            run(d, kind, sea, gates, ideal)
    for kind in ("A", "B"):
        run(5, kind, sea, gates, ideal)
    print("PASS. Absolute discrepancies below 1e-9 for", *sorted(ERRORS))
    print("Max errors rounded upwards to a power of ten")
    for key in ("resolution", "twirl", "affine", "difference", "fisher",
                "inverse", "eigen_lower", "eigen_upper"):
        exponent = next(k for k in range(-17, -8) if ERRORS[key] <= 10.0**k)
        print(key, "1e" + str(exponent))


if __name__ == "__main__":
    main()
