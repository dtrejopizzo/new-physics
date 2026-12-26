"""Direct spherical sections and unrestricted score pairs for BR2/JR17."""
from itertools import combinations, product
from math import acos, atan2, cos, hypot, pi, sin, sqrt, tau

# Lower endpoints in phase 014 experiments/certificate.txt, in units of 1e-19.
# Retain the exact mirror symmetry and zeros. Order w, x, z, y, off.
SCALE = 10**19
CENTRAL = (
    (520358513572304682, -138757657652982538, 499766806178907582, 0, 1447942220008676),
    (1212591482277750659, 62734969102529970, 704840795287623288, 0, 472522878766781290),
    (849208300303019566, -74074666352571940, 114541971499876978, 275432245815469249, 617429333777777807),
    (1858971520278888518, 270792671898366489, -147614343466104956, 546785382176955225, 1913378736131987927),
    (932852618533559743, -240344725017311568, -247342406484799810, 0, 1201287051305208170),
)
RAW = CENTRAL + tuple((w, x, z, -y, off) for w, x, z, y, off in CENTRAL[2:4])
ETA, V = .8, .133
ROWS = [tuple(x*(2 if row[3] else 1)/SCALE for x in row) for row in CENTRAL]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def solve(a, b, x, y):
    return (x*b[1]-y*a[1])/det(a, b), (y*a[0]-x*b[0])/det(a, b)


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def fibre():
    # Five loads, first and last free. Each constraint is h.(1,n) + r.(F,G) >= 0.
    f, a, b, c, g = [row[:3] for row in ROWS]
    zero = (0.,)*4
    ans = [(zero, (1., 0.))]
    for t, u, w in ((a, b, c), (b, c, a), (c, a, b)):
        m = cross(u, w)
        z = tuple(x/dot(t, m) for x in m)
        ans.append(((z[0], V*z[1], V*z[2], 0.), (-dot(z, f), -dot(z, g))))
    ans.append((zero, (0., 1.)))
    for sign in (-1, 1):
        h, r = [tuple(ROWS[2][3]*x+ROWS[3][3]*y for x, y in zip(ans[2][j], ans[3][j]))
                for j in (0, 1)]
        ans.append((h[:3]+(sign*V,), r))
    return ans


def gauss(order):
    for i in range(order):
        x = cos(pi*(i+.75)/(order+.5))
        for _ in range(10):
            a, b = 1., x
            for j in range(2, order+1):
                a, b = b, ((2*j-1)*x*b-(j-1)*a)/j
            d = order*(a-x*b)/(1-x*x)
            if abs(b/d) < 3e-16:
                break
            x -= b/d
        else:
            raise ArithmeticError("quadrature root")
        yield x, 2/((1-x*x)*d*d)


def heights(planes):
    # y coordinates of the top and bottom of each circle, and of crossings.
    knots = [-1., 1.]
    for k, (h, *u) in enumerate(planes):
        t = hypot(*u[:2])*sqrt(max(0., 1-h*h))
        knots.extend((-h*u[2]-t, -h*u[2]+t))
        for p, *w in planes[:k]:
            axis = cross(u, w)
            z = dot(axis, axis)
            if z < 1e-21:
                continue
            a, b = (p*dot(u, w)-h)/z, (h*dot(u, w)-p)/z
            base = [a*x+b*y for x, y in zip(u, w)]
            rem = 1-dot(base, base)
            if rem >= 0:
                d = axis[2]*sqrt(rem/z)
                knots.extend((base[2]-d, base[2]+d))
    return sorted(max(-1., min(1., x)) for x in knots)


def section(planes, order):
    """Integral of (1,n_x,n_z,n_y) on a spherical intersection of halfspaces."""
    active = []
    for h, *u in planes:
        d = hypot(*u)
        if h < -d:
            return (0.,)*4
        if h < d:
            active.append((h/d, *(x/d for x in u)))
    total = [0.]*4
    knots = heights(active)
    nodes = list(gauss(order))
    for l, r in zip(knots, knots[1:]):
        if r-l < 1e-14:
            continue
        for t, weight in nodes:
            y = .5*(l+r+(r-l)*sin(pi*t/2))
            scale = weight*(r-l)*cos(pi*t/2)/16
            rho = sqrt(max(0., 1-y*y))
            angles = [0., tau]
            for h, a, b, c in active:
                s = rho*hypot(a, b)
                if abs(h+c*y) < s:
                    alpha, beta = atan2(b, a), acos(-(h+c*y)/s)
                    angles.extend(((alpha+beta) % tau, (alpha-beta) % tau))
            angles.sort()
            for i, j in zip(angles, angles[1:]):
                middle = (1., rho*cos((i+j)/2), rho*sin((i+j)/2), y)
                if all(dot(row, middle) >= 0 for row in active):
                    total[0] += scale*(j-i)
                    total[1] += scale*rho*(sin(j)-sin(i))
                    total[2] += scale*rho*(cos(i)-cos(j))
                    total[3] += scale*y*(j-i)
    return tuple(total)


def vertices(order, constraints):
    # Integrate each feasible pairwise intersection on its own patch.
    bases = []
    for i, j in combinations(range(len(constraints)), 2):
        f, a = constraints[i]
        g, b = constraints[j]
        if abs(det(a, b)) < 1e-12:
            continue
        point = [solve(a, b, -x, -y) for x, y in zip(f, g)]
        planes = [tuple(x+dot(p, r) for x, p in zip(h, point))
                  for k, (h, r) in enumerate(constraints) if k not in (i, j)]
        moment = section(planes, order)
        if moment[0] > 1e-14:
            bases.append((neg(a), neg(b), moment, tuple(dot(moment, u) for u in zip(*point))))
    # One objective in each sector of outward normals selects an integrated vertex.
    angles = sorted(set(atan2(-r[1], -r[0]) for _, r in constraints))
    points = []
    for x, y in zip(angles, angles[1:]+[angles[0]+tau]):
        d = cos((x+y)/2), sin((x+y)/2)
        selection = [(m, z) for a, b, m, z in bases if min(solve(*zip(a, b), *d)) > 0]
        mass = tuple(map(sum, zip(*(m for m, _ in selection))))
        assert len(mass) == 4 and abs(mass[0]-1)+hypot(*mass[1:]) < 1e-8, mass
        points.append(tuple(map(sum, zip(*(z for _, z in selection)))))
    return points


def branches(order):
    rows = fibre()
    hull = vertices(order, rows)
    # Inequalities a.(F,G) <= intercept + slope*q on unconditional loads.
    limits = []
    for _, r in rows[:-1]:
        bound = max(dot(neg(r), z) for z in hull)
        face = [z for z in hull if abs(dot(neg(r), z)-bound) < 1e-10]
        if any(hypot(x-u, y-v) > 1e-9 for (x, y), (u, v) in combinations(face, 2)):
            limits.append((neg(r), 0., ETA*bound))
    limits.extend((r, 1., -ETA*h[0]) for h, r in rows[:5])
    c = tuple(sum(row[-1]*r[j] for row, (_, r) in zip(ROWS, rows)) for j in range(2))
    out = []
    last = 0.
    for (a, a0, a1), (b, b0, b1) in combinations(limits, 2):
        if abs(det(a, b)) < 1e-12:
            continue
        p, t = solve(a, b, a0, b0), solve(a, b, a1, b1)
        l, r = 0., 1.
        for d, k, m in limits:
            alpha, beta = k-dot(d, p), dot(d, t)-m
            if abs(beta) < 1e-10:
                if alpha < -1e-10:
                    r = -1.
            elif beta > 0:
                r = min(r, alpha/beta)
            else:
                l = max(l, alpha/beta)
        if r >= l:
            last = max(last, r)
        if r-l > 1e-9 and min(solve(*zip(a, b), *neg(c))) >= -1e-10:
            loads = [(dot(d, p), ETA*h[0]+dot(d, t)) for h, d in rows[:5]]
            price = tuple(dot((v[-1] for v in ROWS), z) for z in zip(*loads))
            out.append((l, r, price, loads))
    assert abs(last-max(row[1] for row in out)) < 1e-10
    return sorted(out)


def eliminate(equations, ray):
    # Seven equations for a homogeneous ray, eight for an affine vertex.
    a = list(equations)
    scale = 1
    pivots = []
    for i in range(8):
        m = len(pivots)
        k = next((u for u in range(m, len(a)) if a[u][i]), None)
        if k is None:
            if i-m >= int(ray):
                return None
            continue
        pivots.append(i)
        a[m], a[k] = a[k], a[m]
        pivot = a[m][i]
        for j in range(m+1, len(a)):
            r = a[j]
            a[j] = (0,)*(i+1)+tuple((pivot*r[t]-r[i]*a[m][t])//scale for t in range(i+1, 9))
        scale = pivot
    denominator = abs(scale)
    num = [0 if i in pivots else denominator for i in range(8)]
    for i, row in reversed(list(zip(pivots, a))):
        num[i] = (row[-1]*denominator-dot(row[i+1:8], num[i+1:]))//row[i]
    assert all(dot(row[:8], num) == denominator*row[-1] for row in equations)
    return tuple(num), denominator


def arrangements(ray):
    zero = (0,)*4
    raw = [r[:4]+(0 if ray else r[4],) for r in RAW]
    eq = [(r[:4]+zero+r[4:], zero+r, r[:4]+neg(r[:4])+(0,)) for r in raw]
    n = 7 if ray else 8
    for k in range(n-7, n//2+1):
        for double in combinations(range(7), k):
            fixed = [row for i in double for row in eq[i][:2]]
            others = [i for i in range(7) if i not in double]
            for single in combinations(others, n-2*k):
                for choices in product(range(3), repeat=len(single)):
                    yield fixed+[eq[i][j] for i, j in zip(single, choices)]


def dual_lines(ray):
    tested = nonsingular = 0
    lines = set()
    for matrix in arrangements(ray):
        tested += 1
        result = eliminate(matrix, ray)
        if result is None:
            continue
        nonsingular += 1
        num, d = result
        a, b = num[:4], num[4:]
        # The mean score is the average of the scores plus half the mean absolute difference.
        h = abs(a[0]-b[0])/d
        t = V*hypot(*((x-y)/d for x, y in zip(a[1:], b[1:])))
        mean_abs = h if h >= t else .5*(t+h*h/t)
        for sign in ((1, -1) if ray else (1,)):
            penalty = sum(max(0, max(sign*dot(a, r[:4]), sign*dot(b, r[:4]))
                              - (0 if ray else d*r[4])) for r in RAW)
            slope = .5*ETA*(sign*(a[0]+b[0])/d+mean_abs)
            lines.add((-penalty/(SCALE*d), slope, a == b))
    print('rays' if ray else 'vertices', 'systems', tested, 'full rank', nonsingular)
    return lines


def envelope(lines, end):
    stack = []
    for p, t, single in sorted(lines, key=lambda row: (row[1], -row[0])):
        if stack and t == stack[-1][2]:
            continue
        while stack:
            left, prev, slope = stack[-1]
            x = (prev-p)/(t-slope)
            if x > left:
                break
            stack.pop()
        stack.append((x if stack else float('-inf'), p, t))
    cuts = [max(x, 0.) for x, p, t in stack]+[end]
    return [(l, min(r, end), p, t) for l, r, (_, p, t) in zip(cuts, cuts[1:], stack)
            if min(r, end)-l > 1e-11]


def display(sequence):
    return ' '.join('%.12f' % (0. if abs(v) < 5e-13 else v) for v in sequence)


def main():
    print('BR2 / JR17    eta 0.8   visibility 0.133')
    print('primal    q left    q right    intercept    slope')
    for order in (32, 72):
        primal = branches(order)
        for l, r, price, loads in primal:
            print(order, display((l, r, *price)))
    end = primal[-1][1]
    rays, lines = dual_lines(True), dual_lines(False)
    for single in (True, False):
        threshold = min(-p/t for p, t, same in rays if t > 0 and (same or not single))
        pieces = envelope([row for row in lines if row[2] or not single], threshold)
        print('single' if single else 'pair', 'recession threshold', display([threshold]))
        for row in pieces:
            print('dual', display(row))
    assert abs(end-threshold) < 1e-11
    assert len(primal) == len(pieces)
    for (l, r, price, loads), line in zip(primal, pieces):
        assert max(abs(a-b) for a, b in zip((l, r, *price), line)) < 1e-11
    print('q  primal  pair  single   loads F A B C G')
    for q in sorted([0., .4, .6, .7]+[row[1] for row in primal]):
        results = []
        for l, r, (p, t), loads in primal:
            if l-1e-12 <= q <= r+1e-12:
                u = tuple(x+y*q for x, y in loads)
                assert min(u) >= -1e-11 and max(u) <= 1+1e-11
                law = tuple(sum(row[j]*z for row, z in zip(ROWS, u)) for j in (0, 1, 2, 4))
                assert hypot(law[0]-ETA*q, law[1], law[2], law[3]-p-t*q) < 1e-11
                results.append((p+t*q, u))
        pair = max(p+t*q for p, t, _ in lines)
        single = max(p+t*q for p, t, same in lines if same)
        assert all(abs(primal_cost-pair) < 1e-11 for primal_cost, _ in results)
        assert not q or pair > single
        print(display((q, results[0][0], pair, single, *results[0][1])))
    print('PASS')


if __name__ == '__main__':
    main()
