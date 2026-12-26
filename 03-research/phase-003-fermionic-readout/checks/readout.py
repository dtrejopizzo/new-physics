"""No dependencies. Two continuum quadratures and finite Slater enumeration."""
from cmath import exp
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations, permutations
from math import cos, factorial, fsum, pi, sin, sqrt


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def csum(terms):
    values = list(terms)
    return complex(fsum(z.real for z in values), fsum(z.imag for z in values))


def finite():
    # Columns e,v,w,u,z,o. Unnormalized orthogonal rows.
    sea = [[1,0,0,1,0,1], [0,1,1,0,1,0]]
    extras = [[1,0,0,-1,0,0], [0,1,0,0,-1,0]]
    eta = F(4, 5)

    def read(c, s, f):
        rows = [[e, c*v-s*w, s*v+c*w, u, z, o] for e,v,w,u,z,o in sea+[f]]
        probs = [F(0)]*4
        for cols in combinations(range(6), 3):
            det = 0
            for i,j,k in permutations(range(3)):
                sign = (-1)**((i>j)+(i>k)+(j>k))
                det += sign*rows[0][cols[i]]*rows[1][cols[j]]*rows[2][cols[k]]
            weight = F(det*det, 18)
            x, y = (eta if a in cols else F(0) for a in (0,1))
            for m, p in enumerate((x*y, x*(1-y), (1-x)*y, (1-x)*(1-y))):
                probs[m] += weight*p
        require(sum(probs) == 1, probs)
        return probs

    for c,s,answer in ((1,0,F(2,5)), (F(4,5),F(3,5),F(58,125))):
        a,b = [read(c,s,f) for f in extras]
        distance = sum(abs(x-y) for x,y in zip(a,b))/2
        require(distance == answer, (distance, answer))
        print("finite CAR", c, s, "TV", distance)


def gauss(n):
    # Legendre roots and quadrature weights on [-1/2,1/2].
    def at(x):
        a,b = 1., x
        for k in range(2,n+1):
            a,b = b, ((2*k-1)*x*b-(k-1)*a)/k
        return b, n*(a-x*b)/(1-x*x)
    for i in range(n):
        x = cos(pi*(i+.75)/(n+.5))
        for _ in range(12):
            val,der = at(x)
            x -= val/der
        val,der = at(x)
        require(abs(val)<1e-11, (i,val))
        yield x/2, 1/((1-x*x)*der*der)


def sinc_and_derivative(x):
    if abs(x) < 1e-4:
        return 1-(pi*x)**2/6+(pi*x)**4/120, -pi*pi*x/3+pi**4*x**3/30
    value = sin(pi*x)/(pi*x)
    return value, (cos(pi*x)-value)/x


def functions(t):
    omega = -2j*pi*1.05
    phase = exp(omega*t)
    raw = []
    for k in (0.5,1.5):
        a,b = sinc_and_derivative(2*t-k)
        c,d = sinc_and_derivative(2*t+k)
        raw.append((a+c,2*(b+d)))
    raw.append((1j*sqrt(12)*t, 1j*sqrt(12)))
    return [(phase*f, phase*(g+omega*f)) for f,g in raw]


def quadrature(n):
    grid = list(gauss(n))
    require(abs(fsum(w for t,w in grid)-1) < 1e-13, "bad quadrature")
    basis = [functions(t) for t,w in grid]
    gram,sea = {},{}
    for m in range(3):
        for k in range(3):
            g = csum(w*u[m][0].conjugate()*u[k][0] for (_,w),u in zip(grid,basis))
            accum = []
            for i,(t,w) in enumerate(grid):
                a,b = basis[i][m]
                c,d = basis[i][k]
                accum.append(w*w*(b.conjugate()*c-a.conjugate()*d)/2)
                for j in range(i):
                    z,v = grid[j]
                    term = a.conjugate()*basis[j][k][0]-basis[j][m][0].conjugate()*c
                    accum.append(w*v*term/(t-z))
            gram[m,k] = g
            sea[m,k] = g/2+1j*csum(accum)/(2*pi)
    return gram,sea


def polynomial():
    # Real coefficients of (-i)^j y^j, y=2t. No grid or sinc evaluations.
    with localcontext() as ctx:
        ctx.prec = 70
        p = D("3.141592653589793238462643383279502884197169399375105820974944592307816")
        def moment(i):
            return D(0) if i%2 else D(2)/(i+1)
        def choose(n,k):
            return factorial(n)//(factorial(k)*factorial(n-k))
        degree = 72
        coeff = []
        for k in (1,3):
            cq = [(-1)**j*(p*k/2)**(2*j)/factorial(2*j) for j in range(35)]
            mq = [sum(val*moment(i+2*j) for j,val in enumerate(cq)) for i in range(degree+1)]
            coeff.append([p**n/factorial(n)*sum(choose(n,i)*D("1.05")**(n-i)*mq[i]
                         for i in range(n+1)) for n in range(degree+1)])
        coeff.append([D(0)]+[-D(3).sqrt()*(p*D("1.05"))**n/factorial(n) for n in range(degree)])
        g = {(i,j): D(0) for i in range(3) for j in range(3)}
        s = g.copy()
        for m in range(degree+1):
            for n in range(degree+1):
                phase = (m-n)%4
                if phase%2 == 0:
                    val = moment(m+n)/2*(1 if phase == 0 else -1)
                    dest = g
                else:
                    # antisymmetrized monomial quotient divided by y-z
                    a,b = max(m,n), min(m,n)
                    val = sum(moment(a-1-i)*moment(b+i) for i in range(a-b))/(8*p)
                    val *= (1 if m>n else -1)*(-1 if phase == 1 else 1)
                    dest = s
                for i,j in dest:
                    dest[i,j] += coeff[i][m]*coeff[j][n]*val
        return ({k:float(x) for k,x in g.items()}, {k:float(s[k]+g[k]/2) for k in g})


def dot(x,m,y):
    return csum(a.conjugate()*m[i,j]*b for i,a in enumerate(x) for j,b in enumerate(y))


def combine(a,x,b,y):
    return [a*v+b*w for v,w in zip(x,y)]


def readout(g,sea):
    a,b,w = [1,0,0],[0,1,0],[0,0,1]
    s = 1/sqrt(2)
    inp = [combine(s,a,z*1j*s,b) for z in (1,-1)]
    r = sqrt(g[0,0].real)
    t = g[0,1].real/r
    u = sqrt(g[1,1].real-t*t)
    alpha = [1/r,0,0]
    beta = [-t/r/u,1/u,0]
    e,v = [combine(s,alpha,z*1j*s,beta) for z in (1,-1)]
    d = r*u
    coupling = dot(w,sea,v)
    require(abs(coupling)>1e-9, "odd auxiliary has zero coupling")
    w = [x*coupling/abs(coupling) for x in w]
    c = dot(w,sea,w).real
    rho = abs(coupling)
    step = 2*rho/(c+sqrt(c*c+4*rho*rho))
    co = 1/sqrt(1+step**2)
    si = co*step
    print("d, sea(e), sea(v), sea(w), abs(w*Av)", *(f"{x:.8f}" for x in
          (d,dot(e,sea,e).real,dot(v,sea,v).real,c,rho)))
    print("cos, sin, phase.real, phase.imag", *(f"{x:.8f}" for x in
          (co,si,w[2].real,w[2].imag)))
    print("eta setting   label    11         10         01         00")
    for eta in (.8,.4):
        for label,mode,sign in (("signal",v,0),("tilted",combine(co,v,-si,w),1),
                                ("reverse",combine(co,v,si,w),-1),
                                ("empty",combine(co,v,-si,w),0)):
            require(abs(dot(e,g,mode))<1e-10 and abs(dot(mode,g,mode)-1)<1e-10, label)
            words = []
            for name,f in zip(("+","-"),inp):
                def cov(x,y):
                    common = 0 if label=="empty" else dot(x,sea,y)
                    return eta*(common+dot(x,g,f)*dot(f,g,y))
                x,y = cov(e,e).real, cov(mode,mode).real
                joint = x*y-abs(cov(e,mode))**2
                prob = [joint,x-joint,y-joint,1-x-y+joint]
                require(min(prob)>=-1e-10 and abs(sum(prob)-1)<1e-10, prob)
                words.append(prob)
                print(f"{eta:.1f} {label:9} {name}    ",*(f"{z:.8f}" for z in prob))
            tv = sum(abs(x-y) for x,y in zip(*words))/2
            k = abs(dot(v,g,mode))**2
            change = 0 if label=="empty" else eta*(dot(mode,sea,mode).real-k*dot(e,sea,e).real)
            predicted = eta*d*max(1,1-change,k+change)
            require(abs(tv-predicted)<1e-10, (tv, predicted))
            if sign == 1:
                require(abs(tv-eta*d*(1+eta*(2*co*si*rho-c*si*si)))<1e-10, label)
            print("TV, success", f"{tv:.8f} {(1+tv)/2:.8f}")


if __name__ == "__main__":
    finite()
    model = polynomial()
    for n in (64,96):
        est = quadrature(n)
        require(max(abs(left[key]-right[key]) for left,right in zip(model,est)
                    for key in left) < 1e-8, ("Gram/sea comparison", n))
        print("moments vs quadrature passed", n)
    readout(*model)
