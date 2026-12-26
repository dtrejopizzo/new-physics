"""Posterior quadrature for two paired number-level coherences and controls."""
from math import comb, cos, erf, exp, factorial, fsum, pi, sin, sqrt

ETA = 4 / 5
CASES = ((1, 1), (1, -1), (-1, -1), (-1, 1), (0, 0))
NAMES = ("++", "+-", "--", "-+", "vacuum")
SQ2 = sqrt(2)
SQ24 = sqrt(24)
SQ5 = sqrt(5)
ERRORS = {}


def compare(name, x, y):
    error = abs(x - y)
    if not error < 1e-8:
        raise ArithmeticError((name, x, y, error))
    ERRORS[name] = max(error, ERRORS.get(name, 0.0))


def hermite(x):
    """Physicists' H7 and H6."""
    prev, curr = 1., 2*x
    for k in range(1, 7):
        prev, curr = curr, 2*x*curr - 2*k*prev
    return curr, prev


def gaussian():
    result = []
    for start in (0., .82, 1.67, 2.65):
        x = start
        for _ in range(8):
            h7, h6 = hermite(x)
            x -= h7/(14*h6)
        w = 2**6 * factorial(7) / (7*hermite(x)[1])**2
        result.append((x, w))
        if start:
            result.append((-x, w))
    for k in range(14):
        moment = 0 if k % 2 else factorial(k)/(4**(k//2)*factorial(k//2))
        compare("hermite", fsum(w*x**k for x, w in result), moment)
    return result


def amplitudes(z):
    """Positive amplitude squares for (a,b), their conjugates and vacuum."""
    r = 1j*z*z*z*z/SQ24
    t = z*r/SQ5
    l0 = abs(1+r)**2/4
    l1 = abs(1-r)**2/4
    h0 = abs(z+t)**2/4
    h1 = abs(z-t)**2/4
    return l0+h0, l0+h1, l1+h1, l1+h0, 1.0


def posterior(q, p, nodes):
    """Mass, unnormalized posterior vector and squared norm integral."""
    m = [[0.0]*4 for _ in CASES]
    for u, v, w in nodes:
        x = q/2+u
        y = p/2+v
        z = complex(x-q, y-p)/SQ2
        r2 = x*x+y*y
        for row, h in zip(m, amplitudes(z)):
            t = w*h
            row[0] += t
            row[1] += t*x
            row[2] += t*y
            row[3] += t*r2
    return m


def risks(count, nodes):
    size = 32/count
    grid = [-16+(i+.5)*size for i in range(count)]
    totals = [[0.0]*11 for _ in CASES]
    for q in grid:
        for p in grid:
            scale = size*size * exp(-(q*q+p*p)/4)/(4*pi)
            obs = posterior(q, p, nodes)
            for k, (row, moments) in enumerate(zip(totals, obs)):
                m, x, y, r2 = moments
                gain = 1/2 if k == 4 else 2/9
                if m <= 0:
                    raise ArithmeticError(("zero output mass", q, p, k))
                sqmean = (x*x+y*y)/m
                variance = r2-sqmean
                affine = r2-2*gain*(q*x+p*y)+gain**2*(q*q+p*p)*m
                penalty = ((gain*q*m-x)**2+(gain*p*m-y)**2)/m
                if variance < -1e-10*m:
                    raise ArithmeticError(("posterior variance", k, variance))
                values = (m, m*q, m*p, m*q*q, m*p*p, m*q*p,
                          r2, variance, sqmean, affine, penalty)
                for j, val in enumerate(values):
                    row[j] += scale*val
    answer = []
    for k, row in enumerate(totals):
        var_y = 2 if k == 4 else 4.5
        for value, target in zip(row, (1, 0, 0, var_y, var_y, 0, 2)):
            compare("moments", value, target)
        mass, cond, recovered, linear, extra = row[0], *row[7:]
        compare("total", 1-ETA+ETA*mass, 1)
        compare("posterior", cond, 2-recovered)
        compare("linear", linear, 2-2/var_y)
        compare("penalty", linear-cond, extra)
        if k == 4:
            compare("vacuum", cond, 1)
        risk = 2*(1-ETA)+ETA*cond
        answer.append((mass, cond, risk, ETA*extra))
    for i in (0, 1):
        compare("conjugate", answer[i][2], answer[i+2][2])
    print("N", count, "seed click_mass click_risk total_risk total_affine_excess")
    for name, row in zip(NAMES, answer):
        print(name, *(f"{x:.11f}" for x in row))
    print("gap (+- minus ++)", f"{answer[1][2]-answer[0][2]:.11f}")
    return totals


def density_polys(q, p, shifted, nodes):
    if shifted:
        return [row[0] for row in posterior(q, p, nodes)]
    return amplitudes(-complex(q, p)/SQ2)


def marginals(shifted, rule, nodes):
    """Rotate a projected coordinate and integrate the other one."""
    var = 1 + int(shifted)
    tilt = 0.0
    for phi in (0, pi/2, pi/8):
        for coordinate in (-6., -3., -2., -1., 0., 1., 2., 3., 6.):
            marg = [0.0]*4
            base = exp(-coordinate**2/(2*var))/sqrt(2*pi*var)
            for u, weight in rule:
                other = sqrt(2*var)*u
                q = coordinate*cos(phi)-other*sin(phi)
                p = coordinate*sin(phi)+other*cos(phi)
                for i, val in enumerate(density_polys(q, p, shifted, nodes)[:4]):
                    marg[i] += base*weight*val
            if phi == pi/8:
                tilt = max(tilt, abs(marg[0]-marg[1]))
            else:
                for value in marg[1:]:
                    compare("axes", value, marg[0])
    if not tilt > 1e-5:
        raise ArithmeticError(("absent rotated contrast", tilt))
    print("largest mesh |density(++)-density(+-)| at pi/8", f"{tilt:.10f}")


def legendre16():
    """Independent finite-interval integration nodes."""
    def evaluate(x):
        prev, curr = 1., x
        for n in range(2, 17):
            prev, curr = curr, ((2*n-1)*x*curr-(n-1)*prev)/n
        return curr, 16*(prev-x*curr)/(1-x*x)

    for j in range(1, 17):
        x = cos(pi*(j-.25)/16.5)
        for _ in range(8):
            f, df = evaluate(x)
            x -= f/df
        yield x, 2/((1-x*x)*evaluate(x)[1]**2)


def gamma(n, t):
    return factorial(n-1)*(1-exp(-t)*fsum(t**j/factorial(j) for j in range(n)))


def disk_mass(shifted):
    if not shifted:
        return sum(gamma(n+1, 8)/factorial(n) for n in (0, 1, 4, 5))/4
    return sum(comb(n, j)*gamma(j+1, 4)/(2**n*factorial(j))
               for n in (0, 1, 4, 5) for j in range(n+1))/4


def disk_mean(a, b, shifted):
    if shifted:
        x = gamma(3, 4)/(4*SQ24)
        y = (gamma(4, 4)+5*gamma(3, 4))/(8*sqrt(120))
    else:
        x = gamma(3, 8)/SQ24
        y = gamma(4, 8)/sqrt(120)
    return -ETA*(a*x+b*y)/pi


def sectors(shifted, nodes, offset):
    rule = list(legendre16())
    compare("legendre", sum(w for x, w in rule), 2)
    var = 1+int(shifted)
    bins = [[0., 0.] for _ in CASES]
    for side in range(8):
        for x, wx in rule:
            angle = offset+(side+(x+1)/2)*pi/4
            for panel in range(4):
                for y, wy in rule:
                    r = panel+(y+1)/2
                    w = (pi/8)*wx*(wy/2)*r*ETA*exp(-r*r/(2*var))/(2*pi*var)
                    polys = density_polys(r*cos(angle), r*sin(angle), shifted, nodes)
                    for counts, prob in zip(bins, polys):
                        counts[side % 2] += w*prob
    for name, (a, b), (pos, neg) in zip(NAMES, CASES, bins):
        mean = pos-neg
        mass = disk_mass(shifted) if a else 1-exp(-8/var)
        compare("disk", pos+neg, ETA*mass)
        if offset:
            compare("rotation", mean, 0)
        else:
            compare("mask", mean, disk_mean(a, b, shifted))
            print(name, *(f"{x:.10f}" for x in (pos, neg, 1-pos-neg, mean)))


def octant_formula(a, b, finite):
    """Closed radial expressions at s=1 for an octant and the overflow."""
    coeff = [sum(comb(n, j)*2**(-n) for n in (0, 1, 4, 5) if j <= n)
             / (4*factorial(j)) for j in range(6)] if a else [1.]
    if finite:
        mass = disk_mass(True) if a else 1-exp(-4)
        signed = disk_mean(a, b, True)/ETA
        radial = [sqrt(pi)*erf(2)]
        for j in range(1, len(coeff)):
            radial.append((j-.5)*radial[-1] - 4**(j-.5)*exp(-4))
        edge = exp(-4)/(4*pi)
        a4 = edge*sum(c*4**j for j, c in enumerate(coeff))
        b4 = edge*(2*a/SQ24+9*b/sqrt(120))
    else:
        mass = 1
        signed = -(a/(2*SQ24)+2*b/sqrt(120))/pi
        radial = [sqrt(pi)*factorial(2*j)/(4**j*factorial(j))
                  for j in range(len(coeff))]
        a4 = b4 = 0
    along = sum(c*g for c, g in zip(coeff, radial))/(4*pi)
    beta = pi/8
    k0 = 2*sin(beta)*(along-4*a4)
    k1 = 4*b4*(sin(3*beta)/3+sin(5*beta)/5)
    best = 2-64*ETA*(mass*(k0*k0+k1*k1)-2*signed*k0*k1)/(mass**2-signed**2)
    return mass, signed, k0, k1, best


def octants(nodes, continuous):
    rule = list(legendre16())
    # Direct masses and unconditional first moments without score derivatives.
    inside = [[[0.0]*3 for _ in range(8)] for _ in CASES]
    outside = [[[0.0]*3 for _ in range(8)] for _ in CASES]
    for side in range(8):
        for x, wx in rule:
            angle = (side+(x+1)/2)*pi/4
            for panel in range(16):
                rows = inside if panel < 4 else outside
                for y, wy in rule:
                    r = panel+(y+1)/2
                    w = (pi/8)*wx*(wy/2)*r*exp(-r*r/4)/(4*pi)
                    moments = posterior(r*cos(angle), r*sin(angle), nodes)
                    for values, (m, q, p, _) in zip(rows, moments):
                        values[side][0] += w*m
                        values[side][1] += w*q
                        values[side][2] += w*p
    for finite in (True, False):
        print("Octants", "R=4 + overflow" if finite else "full plane")
        print("seed mass_even mass_odd overflow erasure mean_even mean_odd total_risk")
        risks = []
        for k, (a, b) in enumerate(CASES):
            mass, signed, k0, k1, target = octant_formula(a, b, finite)
            total = 1-ETA
            risk = 2.0
            for side in range(8):
                m, q, p = inside[k][side]
                if not finite:
                    t, u, v = outside[k][side]
                    m, q, p = m+t, q+u, p+v
                if m <= 0:
                    raise ArithmeticError(("wedge mass", m))
                sigma = (-1)**side
                angle = (side+.5)*pi/4
                compare("wedge", m, (mass+sigma*signed)/8)
                compare("vector", q, (k0+sigma*k1)*cos(angle))
                compare("vector", p, (k0+sigma*k1)*sin(angle))
                total += ETA*m
                risk -= ETA*(q*q+p*p)/m
            if finite:
                t, u, v = map(sum, zip(*outside[k]))
                compare("overflow", t, 1-mass)
                compare("overflow", u, 0)
                compare("overflow", v, 0)
                total += ETA*t
            compare("total", total, 1)
            compare("octants", risk, target)
            if risk < 2*(1-ETA) + ETA*continuous[k][7] - 1e-8:
                raise ArithmeticError(("grouping", k))
            risks.append(risk)
            even, odd = (mass+signed)/8, (mass-signed)/8
            vals = (ETA*even, ETA*odd, ETA*(1-mass), 1-ETA,
                    (k0+k1)/even, (k0-k1)/odd, risk)
            print(NAMES[k], *(f"{x:.10f}" for x in vals))
        print("gap (+- minus ++)", f"{risks[1]-risks[0]:.10f}")
        compare("conjugate", risks[0], risks[2])
        compare("conjugate", risks[1], risks[3])


def main():
    rule = gaussian()
    nodes = [(x, y, w*v) for x, w in rule for y, v in rule]
    print("s=1, eta=4/5, one fresh electron. Physical measure dq dp.")
    coarse = risks(128, nodes)
    fine = risks(256, nodes)
    for row, ref in zip(fine, coarse):
        for value, target in zip(row, ref):
            compare("grid", value, target)
    for shifted in (False, True):
        print("Gaussian displacement" if shifted else "Centred calibration")
        marginals(shifted, rule, nodes)
        print("seed positive negative zero mean")
        sectors(shifted, nodes, 0)
        sectors(shifted, nodes, pi/8)
    octants(nodes, fine)
    print("PASS. Absolute tolerance 1e-8.", *sorted(ERRORS))


if __name__ == "__main__":
    main()
