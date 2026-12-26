"""Conditional marginal bounds. Integer interval core from phase 019 rotor.py."""
from math import isqrt


D = 10**105
STEP = D//10**11


def check(ok):
    if not ok:
        raise ArithmeticError("interval check failed")


class I:
    def __init__(self, x, y=None):
        self.lo, self.hi = (D*x, D*x) if y is None else (x, y)
        check(type(self.lo) is int and type(self.hi) is int and self.lo <= self.hi)

    def __add__(self, x):
        x = interval(x)
        return I(self.lo+x.lo, self.hi+x.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return (-self)+x

    def __mul__(self, x):
        x = interval(x)
        ab = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return I(min(ab)//D, -(-max(ab)//D))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = interval(x)
        check(x.lo > 0)
        return self*I(D**2//x.hi, -(-D**2//x.lo))

    def sqrt(self):
        check(self.lo >= 0)
        return I(isqrt(D*self.lo), isqrt(D*self.hi)+1)

    def __repr__(self):
        def dec(n):
            j, k = divmod(abs(n), 10**11)
            return ("-" if n < 0 else "")+str(j)+"."+str(k).zfill(11)
        return "["+dec(self.lo//STEP)+", "+dec(-(-self.hi//STEP))+"]"


def interval(x):
    return x if isinstance(x, I) else I(x)


def from_jt4(n):
    return I(n*(D//10**16), (n+1)*(D//10**16))


def dot(x, y):
    check(len(x) == len(y))
    return sum(a*b for a, b in zip(x, y))


def norm(x):
    return dot(x, x).sqrt()


def atanh(x):
    check(x.lo > 0 and x.hi < D)
    if 2*x.hi > D:
        return 2*atanh(x/(1+(1-x*x).sqrt()))
    s = I(0)
    power = x
    ratio = x*x
    for k in range(600):
        s += power/(2*k+1)
        power *= ratio
        if power.hi < D//10**34:
            return s+I(0, power.hi)/(2*k+3)/(1-ratio)
    raise ArithmeticError("series too short")


# The aperture Gram bounds come from phase 012, experiments/target.txt.
g, h, k = map(from_jt4, (9700940527700345, -457423444130659, 1494421591941238))
eta = I(4)/5
v = I(133)/1000
t = eta*(g+k)/2
m = (v*2*h/(g+k), v*(g-k)/(g+k))
e = tuple(x/norm(m) for x in m)

null = tuple(-t*x/(1-t) for x in m)


def atan_recip(n):
    check(n**161 > D)
    return sum(I((-1)**i)/((2*i+1)*n**(2*i+1)) for i in range(80))+I(-1, 1)


pi = 16*atan_recip(5)-4*atan_recip(239)


def integral(x, even):
    # even=True for Cin, False for Si. Bound the alternating omitted term.
    n = 2 if even else 1
    term = x*x/2 if even else x
    total = I(0)
    while n < 1000:
        add = term/n
        error = max(abs(add.lo), abs(add.hi))
        if n*D > max(abs(x.lo), abs(x.hi)) and error < D//10**52:
            return total+I(-error, error)
        total += add
        term = -term*x*x/((n+1)*(n+2))
        n += 2
    raise ArithmeticError("series too short")


def overlap(index, rail):
    def primitive(x):
        high = pi*(2+rail)*x/2
        low = pi*(2-rail)*x/2
        if index % 2:
            return integral(high, True)-integral(low, True)
        return integral(high, False)+integral(low, False)
    sign = (-1)**((index*rail)//2)
    return sign*(primitive(index+1)-primitive(index-1))/(2*pi)


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(a, c):
    return tuple(x*c for x in a)


def minus(a, b):
    return plus(a, scale(b, -1))


def product(r, l):
    x, y = r
    b, d = l
    return scale((x*b+y*d, v*(x*d+y*b), v*(x*b-y*d)), eta/2)


def quadratic(p):
    return p[0]*p[0], p[0]*p[1], p[1]*p[1]


def apply(M, p):
    a, b, c = M
    x, y = p
    return a*x+b*y, b*x+c*y


def contract(A, B):
    return dot(A, B)+A[1]*B[1]


def tr(A):
    return A[0]+A[2]


def det(A):
    return A[0]*A[2]-A[1]*A[1]


def eye():
    return I(1), I(0), I(1)


def uncertain(b):
    check(b.lo >= 0)
    return I(-b.hi, b.hi)


one = I(1)
half = one/2
v2 = v*v
base = (t, *scale(m, t))
count = 10
rails = [(overlap(i, 1), overlap(i, 3)) for i in range(count+1)]
points = [product(p, p) for p in rails]
unseen = base
for a0, a1 in zip(points, points[1:]):
    unseen = minus(unseen, plus(a0, a1))
unseen_mean = scale(unseen[1:], one/unseen[0])
check((v-norm(unseen_mean)).lo > 0)


def at(x, s):
    return x[0]+dot(x[1:], s)


def moments(p, r, s, q):
    # One adjacent pair including its reflection. The lambda density is linear.
    a, b = at(p, s), at(r, s)
    delta = a-b
    i0 = 2*atanh(delta/(a+b))/delta
    i1 = (a*i0-1)/delta
    i2 = (a*i1-half)/delta
    k = [one/(a*b)]
    for i in (i0, i1, i2):
        k.append((a*k[-1]-i)/delta)
    x = p[1:]
    y = minus(r[1:], x)
    def pair(i, j):
        return 2*(i0*x[i]*x[j]+i1*(x[i]*y[j]+y[i]*x[j])+i2*y[i]*y[j])
    answer = (pair(0, 0), pair(0, 1), pair(1, 1))
    c, d = dot(x, q), dot(y, q)
    def factor(j):
        return 2*(c*c*k[j]+2*c*d*k[j+1]+d*d*k[j+2])
    return answer, plus(scale(x, factor(0)), scale(y, factor(1)))


def energy(s, q):
    # Add the null and pool only the unintegrated part of the energy law.
    j = scale(quadratic(null), (1-t)/(1+dot(null, s)))
    y = dot(null, q)/(1+dot(null, s))
    gq = scale(null, (1-t)*y*y)
    for left, right in zip(points, points[1:]):
        block, grad = moments(left, right, s, q)
        j, gq = plus(j, block), plus(gq, grad)
    j = plus(j, scale(quadratic(unseen_mean), unseen[0]/(1+dot(unseen_mean, s))))
    residual = unseen[0]*(v2-dot(unseen_mean, unseen_mean))
    residual = residual/(1+dot(unseen_mean, s))/(1-v2)
    j = tuple(x+uncertain(residual) for x in j)
    tail = unseen[0]*v*v2*dot(q, q)/((1-v)*(1-v))
    gq = tuple(x+uncertain(tail) for x in gq)
    return j, gq


def scalar(s):
    A = v2-(1-t)*(v2-dot(null, null))/(1+dot(null, s))
    J = energy(s, s)[0]
    j = dot(s, apply(J, s))
    P = A-(1-v2)*j
    check((2*j*(1-v2).sqrt()-P).lo > 0)
    print("mean axis j, P, coefficient floor", j, P, one/j+4*one/P)


def trial(u):
    return 2*u/(1+u*u), (1-u*u)/(1+u*u)


def improved(s, q, J, gq, A, W, D0):
    # A two-chord design for the relaxation with only the energy marginal.
    allowance = A-contract(W, J)
    n = scale(q, one/norm(q))
    h = (n[1], -n[0])
    cost = dot(h, apply(W, h))
    j = dot(n, apply(J, n))
    k = dot(n, apply(J, h))
    l = dot(h, apply(J, h))
    y = (allowance+cost*(l-k*k/j))/(1+(cost*(1+k*k/(j*j))).sqrt())
    x = (allowance-y)/cost
    check(x.lo > 0 and y.lo > 0)
    B = plus(J, scale(quadratic(h), x))
    T = scale((B[2], -B[1], B[0]), one/det(B))
    risk = tr(T)+one/y
    tau = one/(y*y)
    a, b, c = T
    R = minus((a*a+b*b, b*(a+c), b*b+c*c), scale(D0, tau))
    correction = contract(R, R).sqrt()*v*(tr(B)+y)/(1-v)
    ns = 1+dot(null, s)
    linear = scale(apply(B, s), -2*v2)
    extra = scale(null, (1-t)*(v2-dot(null, null))/(ns*ns))
    grad = scale(minus(minus(linear, extra), gq), tau)
    grad = tuple(value+uncertain(correction) for value in grad)
    tangent = grad[0]*s[1]-grad[1]*s[0]
    square = tangent*tangent
    upper = risk+I(max(0, square.lo), square.hi)/(norm(grad)+dot(grad, s))
    print("allowance, x, y, chord fraction", allowance, x, y, cost*x/allowance)
    print("energy design F, gradient error, gradient", risk, correction, *grad)
    print("energy design global upper", upper)
    fraction = cost*x/allowance
    check((I(202)/1000-fraction).lo > 0)
    return upper, fraction


def time_harmonic():
    cross = (I(0), I(0), I(0))
    for left, right in zip(rails, rails[1:]):
        cross = plus(cross, product(left, right))
    radius = unseen[0]/2
    return plus(cross, (uncertain(radius), uncertain(v*radius), uncertain(v*radius)))


def mean_score(raw, q, s):
    return dot(raw[1:], q)/at(raw, s)


def angular(s, q):
    # One symmetric angular arc, paired lambda strips near one half.
    first = plus(points[0], points[1])
    rem = minus(base, first)
    d = (I(3)/4, I(-1))
    alpha = -I(12)/5
    direction = scale(rem[1:], one/rem[0])
    loss = (v2-dot(direction, direction))*dot(d, d)
    check(loss.lo > 0)
    harmonic = time_harmonic()
    print("cosine matrix", *harmonic)
    sintheta = ((1-half.sqrt())/2).sqrt()
    check((mean_score(points[0], q, s)-mean_score(points[1], q, s)).lo > 0)
    gain = I(0)
    for i in range(420, 500):
        left, right = I(i)/1000, I(i+1)/1000
        central = plus(scale(points[0], left), scale(points[1], 1-left))
        h = mean_score(central, q, s)
        c = v*norm(minus(d, scale(minus(q, scale(s, h)), alpha)))+alpha*h
        excess = dot(direction, d)-c
        tail_cost = rem[0]*(excess+(excess*excess+loss).sqrt())/2
        a = (left*(1-left)).sqrt()
        b = (right*(1-right)).sqrt()
        event = minus(scale(base, one/8), scale(harmonic, 4*sintheta*I(a.lo, b.hi)/pi))
        paid = dot(d, event[1:])-c*event[0]-tail_cost
        probability = at(event, s)
        centered = probability*(1-probability/at(base, s))
        if paid.lo > 0:
            gain += 2*paid*paid/(1000*alpha*alpha*centered)
        if i in (450, 480, 499):
            print("strip", i, "c, tail cost, excess, mass", c, tail_cost, paid, probability)
    return gain


def hardware(fraction):
    # SA1 inputs rounded outwards from phase 015 experiments/spatial.txt.
    def cut(x):
        unit = D//10**6
        return I(x*unit, (x+1)*unit)
    H = tuple(map(cut, (-784437, 13213582, 14361041)))
    Z = tuple(map(cut, (-5603399, 49074728, 19459616)))
    # Reflected y chords leave all planar coordinates unchanged.
    charge = t-points[0][0]-2*points[1][0]
    h0, h1 = (dot(H, p) for p in points[:2])
    z0, z1 = (dot(Z, p) for p in points[:2])
    check(h0.lo > 0 and h1.hi < 0 and z0.hi < 0 and z1.hi < 0 and charge.lo > 0)
    hpeak = H[0]+v*norm(H[1:])
    zpeak = Z[0]+v*norm(Z[1:])
    check(hpeak.lo > 0 and zpeak.lo > 0)
    hy = (h0*h0/(h0-h1)+charge*hpeak)/t
    zy = charge*zpeak/t
    # Any planar-chord law here has the same required m.
    zmean = Z[0]+dot(Z[1:], m)
    zp = (zmean+(zmean*zmean+(v2-dot(m, m))*dot(Z[1:], Z[1:])).sqrt())/2
    hp = I(115)/100
    havg = (1-fraction)*hy+fraction*hp
    zavg = (1-fraction)*zy+fraction*zp
    supply = t*(I(455)/100-(I(2375)/1000)*havg)
    price = cut(369457)+t*zavg*cut(4738)
    print("h0 h1 z0 z1, residual", h0, h1, z0, z1, charge)
    print("H_y Z_y Z_planar ceilings", hy, zy, zp)
    print("H and tZ ceilings, supply floor, off ceiling", havg, t*zavg, supply, price)
    check(supply.lo > D and (I(370)/1000-price).lo > 0)


def combined():
    # Two score tests with separate marginal projections.
    s = trial(-I(247234)/10**6)
    q = (I(282891)/10**6, I(875732)/10**6)
    p = (-I(536396)/10**6, I(454196)/10**6)
    A = v2-(1-t)*(v2-dot(null, null))/(1+dot(null, s))
    W = minus(eye(), scale(quadratic(s), v2))
    D0 = minus(minus(W, quadratic(q)), quadratic(p))
    check(D0[0].lo > 0 and det(D0).lo > 0)
    h = 1+(tr(D0)+2*det(D0).sqrt()).sqrt()
    j = dot(q, apply(energy(s, q)[0], q))
    harmonic = time_harmonic()
    a, b = at(base, s), 2*at(harmonic, s)
    c, d = dot(base[1:], p), 2*dot(harmonic[1:], p)
    # Positive series avoids cancellation with uncertain tail coefficients.
    ratio = (b/a)*(b/a)
    check(0 < ratio.lo <= ratio.hi < D)
    i2, term = I(0), one
    for k in range(40):
        i2 += term/(2*k+3)
        term *= ratio
    i2 = (i2+I(0, term.hi)/83/(1-ratio))/a
    slope = d-c*b/a
    jt = c*c/a+slope*slope*i2+(1-t)*dot(p, null)*dot(p, null)/(1+dot(null, s))
    print("combined state", *s)
    print("A, sqrt trace, energy and angular penalties", A, h, j, jt)
    print("combined uncorrected", h*h/(A-j-jt))
    # The contrast cap implies (Aq+Bp).score <= v for this choice of axes.
    target = plus((I(0), one), scale(s, v))
    cross = q[0]*p[1]-q[1]*p[0]
    a0 = (target[0]*p[1]-target[1]*p[0])/cross
    b0 = (q[0]*target[1]-q[1]*target[0])/cross
    check(min(a0.lo, b0.lo) > 0)
    check((mean_score(points[0], q, s)-mean_score(points[1], q, s)).lo > 0)
    # Cosines at multiples of pi/64, on the first quadrant.
    cosine = [one, I(0)]
    for _ in range(5):
        fine = [one]
        for x, y in zip(cosine, cosine[1:]):
            fine.extend((((1+x*y-((1-x*x)*(1-y*y)).sqrt())/2).sqrt(), y))
        cosine = fine
    check(len(cosine) == 33)
    correction = I(0)
    for i in range(160):
        lo, hi = I(i)/500, I(i+1)/500
        def high(lam):
            z = plus(scale(points[0], 1-lam), scale(points[1], lam))
            return mean_score(z, q, s)
        first = I(high(hi).lo, high(lo).hi)
        second = I(max(0, high(1-lo).lo), max(0, high(1-hi).hi))
        check((first-second).lo > 0)
        ratio = 4*I((lo*(1-lo)).sqrt().lo, (hi*(1-hi)).sqrt().hi)
        for left, right in zip(cosine, cosine[1:]):
            angular = plus(base, scale(harmonic, ratio*I(right.lo, left.hi)))
            need = a0*first+b0*mean_score(angular, p, s)-v
            gap = mean_score(angular, q, s)-second
            if min(need.lo, gap.lo) <= 0:
                continue
            kappa = need*need/((a0*a0+b0*b0)*(first-second))
            root = 2*gap/((1+4*gap/kappa).sqrt()+1)
            correction += 2*at(angular, s)*root*root/(500*64)
    answer = h*h/(A-j-jt-correction)
    print("joint score coefficients", a0, b0)
    print("additional variance floor and joint lower", correction, answer)
    check(answer.lo > 1908*D)


def main():
    print("unintegrated center mass", unseen[0])
    scalar(e)
    s = trial(-I(392536)/10**6)
    q = (I(19464045)/10**9, I(986670911)/10**9)
    print("state, penalty", *s, *q)
    J, gq = energy(s, q)
    print("energy Jxx Jxz Jzz", *J)
    A = v2-(1-t)*(v2-dot(null, null))/(1+dot(null, s))
    W = minus(eye(), scale(quadratic(s), v2))
    D0 = minus(W, quadratic(q))
    check(D0[0].lo > 0 and det(D0).lo > 0)
    h = 1+(tr(D0)+2*det(D0).sqrt()).sqrt()
    j = dot(q, apply(J, q))
    bound = h*h/(A-j)
    print("A, j, sqrt trace, energy lower", A, j, h, bound)
    upper, fraction = improved(s, q, J, gq, A, W, D0)
    hardware(fraction)
    gain = angular(s, q)
    joint = h*h/(A-j-gain)
    print("angular correction and joint lower", gain, joint)
    print("improvement over energy relaxation", joint-upper)
    check((bound-I(186184829)/10**5).lo > 0)
    check((I(186184831)/10**5-upper).lo > 0)
    check((joint-upper-I(667)/10000).lo > 0)
    combined()
    print("PASS")


if __name__ == "__main__":
    main()


