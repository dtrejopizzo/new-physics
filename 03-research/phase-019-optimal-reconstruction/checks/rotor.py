"""Haar blocks, an unresolved tail and the observed null. No file inputs."""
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


def packet(left, right):
    # Affine functions of a Haar input vector in x,z,y coordinates.
    a, c = left
    b, d = right
    check((a*d-b*c).hi < 0)
    q = (a*a+b*b+c*c+d*d)/2
    r = (a*b+c*d, (a*a+c*c-b*b-d*d)/2, I(0))
    u = (a*c+b*d, (a*a+b*b-c*c-d*d)/2, I(0))
    rows = ((a*d+b*c, a*c-b*d, I(0)),
            (a*b-c*d, (a*a-b*b-c*c+d*d)/2, I(0)),
            (I(0), I(0), a*d-b*c))
    return q, r, u, rows


def block(q, r, u, rows, s):
    alpha = q+v*dot(s, u[:2])
    axis = [r[i]+v*(s[0]*rows[0][i]+s[1]*rows[1][i]) for i in range(3)]
    beta = norm(axis)
    l = [dot(row, axis)/beta for row in rows]
    i0 = atanh(beta/alpha)/beta
    i1 = (1-alpha*i0)/beta
    i2 = -alpha*i1/beta

    def entry(i, j):
        total = i0*u[i]*u[j]+i1*(u[i]*l[j]+u[j]*l[i])+i2*l[i]*l[j]
        total += (i0-i2)*(dot(rows[i], rows[j])-l[i]*l[j])/2
        return total*eta*v*v

    return [entry(i, j) for i, j in pairs]


pairs = ((0, 0), (1, 1), (0, 1), (2, 2))


def pooled(s):
    values = [block(*b, s) for b in packets]
    for weight, p in ((W, tail), (1-t, null)):
        values.append([weight*p[i]*p[j]/(1+dot(s, p)) if i != 2 else I(0)
                       for i, j in pairs])

    x, z, cross, y = map(sum, zip(*values))
    det = x*z-cross*cross
    check(x.lo > 0 and det.lo > 0 and y.lo > 0)
    minimum = (x+z-((x-z)*(x-z)+4*cross*cross).sqrt())/2
    floor = I(min(minimum.lo, y.lo), min(minimum.hi, y.hi))
    check(floor.lo > 0)
    return (x+z)/det+I(1)/y, floor, (x, cross, z, y)


def upper_plane(s):
    base = pooled(s)[0]
    step = I(1)/10**5
    check((I(2)-norm(s)-step).lo > 0)
    grad = []
    for j in range(2):
        def offset(h):
            return pooled(tuple(x+h*int(i == j) for i, x in enumerate(s)))[0]
        grad.append(I(((offset(step)-base)/step).lo, ((base-offset(-step))/step).hi))
    # Rationalize norm(grad)-dot(grad,s) for the exact unit reference s.
    orth = grad[0]*s[1]-grad[1]*s[0]
    return grad, base+orth*orth/(norm(grad)+dot(grad, s))


def report(s):
    base, floor, mat = pooled(s)
    bound = W*(v*v-dot(tail, tail))/(1+dot(s, tail))/(1-v*v)
    lower = base-bound/(floor*floor)
    grad, upper = upper_plane(s)
    print("state x,z", *s)
    print("pooled xx,xz,zz,yy", *mat)
    print("pooled value, least information, trace correction", base, floor, bound)
    print("pooled gradient", *grad)
    print("coefficient lower, upper", lower, upper)
    return lower, upper


def unit(i):
    f = I(i)/10**6
    return 2*f/(1+f*f), (1-f*f)/(1+f*f)


def main():
    global packets, W, tail
    n = 10
    rr = [(overlap(j, 1), overlap(j, 3)) for j in range(n+1)]
    for j, row in enumerate(rr):
        print("row", j, *row)
    for i, ref in enumerate((9482880979825124, 589092347300554,
                             1848839308339187, -2672441661696326)):
        a = rr[i//2][i%2]
        b = from_jt4(ref)
        check(b.lo <= a.lo <= a.hi <= b.hi)
    print("t, m", t, *m)
    print("null vector", *null)
    for count in (1, n):
        packets = [packet(rr[j], rr[j+1]) for j in range(count)]
        W = t-eta*sum(b[0] for b in packets)
        tail = tuple((t*m[i]-eta*v*sum(b[2][i] for b in packets))/W for i in range(2))
        check((v-norm(tail)).lo > 0 and (v-norm(null)).lo > 0)
        print("block pairs", count)
        print("unresolved mass, vector and length", W, *tail, norm(tail))
        print("mean direction")
        report(e)
        lo, hi = -10**6, 10**6
        while hi-lo > 1:
            i = (lo+hi)//2
            x, z = unit(i)
            g1, g2 = upper_plane((x, z))[0]
            slope = g1*z-g2*x
            if slope.lo+slope.hi > 0:
                lo = i
            else:
                hi = i
        print("selected rational parameter", lo, "/ 1000000")
        lower, upper = report(unit(lo))
        if count == n:
            check(lower.lo*10**5 > 213329742*D)
            check(upper.hi*10**5 < 213329744*D)
    print("PASS")


if __name__ == "__main__":
    main()
