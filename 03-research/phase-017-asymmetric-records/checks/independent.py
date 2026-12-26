"""Independent full-word LP check for phase 017, AP and AT4 (Example I).

Use the midpoints of the BR2 10^-19 cells (exact symmetry zeros) and
JT4 10^-16 cells. Truncate sqrt(159) down at 24 decimal places. All LP
arithmetic is exact for these rational inputs. The display rounds via
binary64. This is a numerical cross-check, not an interval certificate.

One column per (target label, charged word), plus seven failure slacks
and the centre mass t. Word 000 has no success column. Impose all four
Pauli equations on every label. No grouped capacities, sign ansatz,
projected coordinates, or analytic price and switch formulas enter.
"""
from fractions import Fraction as Q
from math import isqrt


RAW = (
    (520358513572304682, -138757657652982538, 499766806178907582, 0, 1447942220008676),
    (1212591482277750659, 62734969102529970, 704840795287623288, 0, 472522878766781290),
    (849208300303019566, -74074666352571940, 114541971499876978, 275432245815469249, 617429333777777807),
    (1858971520278888518, 270792671898366489, -147614343466104956, 546785382176955225, 1913378736131987927),
    (932852618533559743, -240344725017311568, -247342406484799810, 0, 1201287051305208170),
)


def check(condition):
    if not condition:
        raise ArithmeticError("independent LP check")


def words():
    # Each raw tuple is in (w, x, z, y, off) order.
    def opposite(row):
        w, x, z, y, off = row
        return w, x, z, -y, off

    f, a, b, c, g = [tuple(Q(2*k+1, 2*10**19) if k else Q(0) for k in row)
                     for row in RAW]
    return f, a, b, opposite(b), c, opposite(c), g


def mirror(law):
    return [(p/2, (x, sign*y, z)) for p, (x, y, z) in law for sign in (1, -1)]


def dot(a, b):
    check(len(a) == len(b))
    return sum(x*y for x, y in zip(a, b))


def temporal():
    gram = (9700940527700345, -457423444130659, 1494421591941238)
    a, b, d = [Q(2*k+1, 2*10**16) for k in gram]
    m = (a+d)*2/5
    mu = (2*b/(a+d), Q(0), (a-d)/(a+d))
    n = (Q(-3, 4), Q(1, 5), Q(isqrt(159*10**48), 20*10**24))
    delta = [x-y for x, y in zip(n, mu)]
    length = (1-dot(mu, mu))/dot(delta, delta)
    other = tuple(x-length*y for x, y in zip(mu, delta))
    p = length/(1+length)
    check(max(abs(dot(v, v)-1) for v in (n, other)) < Q(1, 10**24))
    check(tuple(p*x+(1-p)*y for x, y in zip(n, other)) == mu)
    return m, [(p, n), (1-p, other)]


def pivot(table, i, j):
    unit = [x/table[i][j] for x in table[i]]
    for k, row in enumerate(table):
        if k != i and row[j]:
            table[k] = [a-row[j]*b for a, b in zip(row, unit)]
    table[i] = unit


def solve(law, slope=None, cap=None):
    """Lexicographically minimize (-t, off) or (off - slope*t, t).
    An optional t ceiling adds one slack. Reaching it solves a fixed-t LP.
    Start with t=0, any four spanning words per label at zero and all
    slacks basic. Bland's rule handles degenerate pivots. The final two
    rows hold reduced costs and negated objective values on the RHS.
    """
    raw = words()
    v = Q(133, 1000)
    check(sum(p for p, n in law) == 1)
    size = 7*len(law)
    width = size + 7 + int(cap is not None) + 1
    equations = []
    basis = []
    for j, (p, (x, y, z)) in enumerate(law):
        for k, target in enumerate((1, v*x, v*z, v*y)):
            row = [Q(0)]*(width+1)
            row[7*j:7*j+7] = [word[k] for word in raw]
            row[width-1] = -p*target
            equations.append(row)
            basis.append(7*j+k)
    for i in range(7):
        row = [Q(0)]*(width+1)
        for j in range(len(law)):
            row[7*j+i] = Q(1)
        row[size+i] = row[-1] = Q(1)
        equations.append(row)
        basis.append(size+i)
    if cap is not None:
        row = [Q(0)]*(width+1)
        row[size+7] = row[width-1] = Q(1)
        row[-1] = cap
        equations.append(row)
        basis.append(size+7)

    price = [word[4] for word in raw]*len(law) + [Q(0)]*(width-size)
    mass = [Q(0)]*(width-1) + [Q(1)]
    if slope is None:
        costs = ([-x for x in mass], price)
    else:
        costs = ([a-slope*b for a, b in zip(price, mass)], mass)
    # Pivot replaces whole rows, preserving the original equations.
    table = equations + [c+[Q(0)] for c in costs]
    for i, j in enumerate(basis):
        k = next(k for k in range(i, len(basis)) if table[k][j])
        table[i], table[k] = table[k], table[i]
        pivot(table, i, j)
    while True:
        j = next((j for j in range(width)
                  if (table[-2][j], table[-1][j]) < (0, 0)), None)
        if j is None:
            break
        _, _, i = min((table[i][-1]/table[i][j], var, i)
                      for i, var in enumerate(basis) if table[i][j] > 0)
        pivot(table, i, j)
        basis[i] = j
    solution = [Q(0)]*width
    for i, j in enumerate(basis):
        solution[j] = table[i][-1]
    check(min(solution) >= 0)
    check(all(dot(row[:-1], solution) == row[-1] for row in equations))
    check(all(dot(c, solution) == -r[-1] for c, r in zip(costs, table[-2:])))
    return solution[-1], dot(price, solution)


def gradient(left, right):
    return (right[1]-left[1])/(right[0]-left[0])


def frontier(law):
    """Find the lower polygon from the origin to the maximum t.
    If minimizing price minus chord slope times t reaches the chord,
    both ends are optimal and all intermediate prices follow by mixing.
    Otherwise the leftmost minimizing point is a new interior vertex.
    """
    def split(left, right):
        slope = gradient(left, right)
        t, price = solve(law, slope=slope)
        difference = price-left[1]-slope*(t-left[0])
        if difference == 0:
            return [left]
        check(difference < 0 and left[0] < t < right[0])
        return split(left, (t, price)) + split((t, price), right)

    end = solve(law)
    check(0 < end[0] < Q(4, 5))
    return split((Q(0), Q(0)), end) + [end]


def interpolate(curve, t):
    for a, b in zip(curve, curve[1:]):
        if a[0] <= t <= b[0]:
            return a[1] + (t-a[0])*gradient(a, b)
    raise ArithmeticError("outside domain")


def display(label, *numbers):
    print(label, *(format(float(x), ".14f") for x in numbers))


def close(actual, rounded):
    check(len(actual) == len(rounded))
    check(all(abs(a-Q(b)) < Q(1, 10**13) for a, b in zip(actual, rounded)))


def trial(label, law, t, expected):
    prices = []
    for target in (law, mirror(law)):
        reached, price = solve(target, cap=t)
        check(reached == t)
        prices.append(price)
    display(label+" t costs gap", t, *prices, prices[0]-prices[1])
    close(prices, expected)
    return prices


def main():
    pair = [(Q(1, 2), (Q(-4*s, 5), Q(3*s, 5), Q(0))) for s in (1, -1)]
    curves = [frontier(law) for law in (pair, mirror(pair))]
    for name, curve in zip(("AP paired", "AP reflected"), curves):
        for a, b in zip(curve, curve[1:]):
            display(name+" right t price slope", *b, gradient(a, b))
    # Compare only after discovering all vertices. Rounded comparison
    # values come from experiments/calibrated.txt, with tolerance 10^-13.
    close([t for t, p in curves[0][1:]], (".454784623277868", ".456349585009099", ".595456412056259"))
    close([t for t, p in curves[1][1:]], (".455221405767465", ".514218585977410", ".609711998266242"))
    end = min(c[-1][0] for c in curves)
    knots = sorted({t for c in curves for t, p in c if t <= end})
    gaps = [(interpolate(curves[0], t)-interpolate(curves[1], t), t) for t in knots]
    check(gaps[0][0] == gaps[1][0] == 0 and all(g > 0 for g, t in gaps[2:]))
    gap, peak = max(gaps)
    check(peak == curves[1][-2][0] and sum(g == gap for g, t in gaps) == 1)
    for label, t, expected in (
        ("AP trial", Q(1, 2), (".465656669874735", ".465238342678317")),
        ("AP peak", peak, (".479402590654900", ".478852714820825")),
    ):
        prices = trial(label, pair, t, expected)
        check(prices == [interpolate(c, t) for c in curves])
    m, skew = temporal()
    trial("AT4", skew, m, (".369624119175004", ".369462775725122"))
    print("PASS")


if __name__ == "__main__":
    main()
