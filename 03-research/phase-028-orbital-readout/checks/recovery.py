"""Phase-sensitive compressed collision effects. Deterministic finite check, not intervals."""
import cmath
from math import pi, sin, cos, sqrt, acos, asin


def need(ok):
    if not ok:
        raise ArithmeticError("collision projection")


def integrate(n):
    # Gauss nodes from the Legendre recurrence, x in (0,1).
    for i in range(n):
        x = cos((i+.75)*pi/(n+.5))
        for _ in range(15):
            a, b = 1., x
            for t in range(2, n+1):
                a, b = b, ((2*t-1)*x*b-(t-1)*a)/t
            derivative = n*(x*b-a)/(x*x-1)
            step = b/derivative
            x -= step
            if abs(step) < 4.e-16:
                break
        need(abs(step) < 1.e-14)
        yield (x+1)/2, 1/((1-x*x)*derivative**2)


def invert(mat, sources):
    # Complex symmetric LDL^T (no conjugation). Positive real part.
    dim = len(mat)
    L = [[0j]*dim for _ in range(dim)]
    D = []
    for j in range(dim):
        row = L[j]
        v = [D[t]*row[t] for t in range(j)]
        pivot = mat[j][j]-sum(a*b for a, b in zip(row, v))
        need(abs(pivot) > 1.e-10)
        D.append(pivot)
        for i in range(j+1, dim):
            L[i][j] = (mat[i][j]-sum(a*b for a, b in zip(L[i], v)))/pivot
    ans = []
    for source in sources:
        y = []
        for j in range(dim):
            y.append(1j*source[j]-sum(a*b for a, b in zip(L[j], y)))
        z = [0j]*dim
        for j in reversed(range(dim)):
            z[j] = y[j]/D[j]-sum(L[t][j]*z[t] for t in range(j+1, dim))
        need(max(abs(sum(t*s for t,s in zip(row,z))-1j*rhs)
                 for row,rhs in zip(mat,source)) < 1.e-11)
        ans.append(z)
    return ans


def inner(x, y):
    return sum(a.conjugate()*b for a,b in zip(x,y))


def shell(E, order, n, U):
    c = 1-E/8
    s = sqrt(1-c*c)
    coeff = [0j]*(2*n+1)
    count = 5*n+order
    for j in range(count):
        u = sin((j+.5)*pi/(2*count))
        for scale, side in ((c, 1), (s, 1j)):
            a = u*scale
            K = 2*acos(a) if side == 1 else 2*asin(a)
            weight = side/(8*count*sqrt(1-a*a))
            for t in range(2*n+1):
                coeff[t] += cos(t*K)*weight
    coeff[0] += 1/U
    src = [[0j]*(n+1) for _ in range(3)]
    diff = [[0j]*n for _ in range(2)]
    left = max(E-2.05, .05)
    width = E/2-left
    # Direct integration in the first individual energy, on one half of the shell.
    for x, w in integrate(order):
        a = left+width*x
        b = E-a
        K = acos(1-a/4)-acos(1-b/4)
        v = sqrt(a*(8-a)*b*(8-b))
        weight = w*width*cos(pi*(a-1.05)/2)*cos(pi*(b-1.05)/2)/sqrt(2*v)
        plus, minus = [2], []
        for p, q in ((2*pi*a, 2*pi*b),(-32*sqrt(a),-32*sqrt(b))):
            A, B = cmath.exp(1j*p), cmath.exp(1j*q)
            plus.append(A+B)
            minus.append(A-B)
        for t in range(n+1):
            x1, x2 = weight*cos(t*K), weight*sin(t*K)
            for k in range(3):
                src[k][t] += x1*plus[k]
            if t:
                for k in range(2):
                    diff[k][t-1] += x2*minus[k]
    results = []
    for sign, start, vectors in ((1,0,src),(-1,1,diff)):
        gram = [[(coeff[abs(i-j)]+sign*coeff[i+j])/2
                 for j in range(start,n+1)] for i in range(start,n+1)]
        z = invert(gram,vectors)
        # Anti-Hermitian resolvent part in (1) gives the weighted Gram of z.
        def gain(i,j):
            return (inner(z[i], vectors[j])+inner(vectors[i],z[j]))/(2*pi)
        for i in range(len(z)):
            need(gain(i,i).real >= -1.e-11)
            results.append(gain(i,i))
        if start==0:
            results.extend([gain(0,1),gain(0,2)])
    return results


def trial(order, n=40, U=2000):
    values = [0j]*7
    for x, w in integrate(order):
        for shift in (.1,2.1):
            row = shell(shift+2*x,order,n,U)
            for j, val in enumerate(row):
                values[j] += 2*w*val
    dark = (1-values[0].real)/2
    answer = [dark]
    for j, name in enumerate(("temporal","spatial")):
        m = h = 0j
        for x, w in integrate(order*4):
            u = .05+2*x
            angle = 2*pi*u if j==0 else -32*sqrt(u)
            phase = cmath.exp(1j*angle)
            weight = w*2*cos(pi*(u-1.05)/2)**2
            m += weight*phase
            h += weight*phase**2
        q = (1-values[1+j].real+values[5+j].real)/2
        z = (m-values[3+j])/2
        need(abs(z)**2<=dark*q and q>=(1-abs(m)**2)/4-1.e-10)
        need(abs(m)<.19 and abs(h)<.10 and q <= 1)
        if j==0:
            need(abs(m)+abs(h) < 1.e-10)
        # Coherent inputs f + b g, normalization in a nonorthogonal basis.
        for b in (0,1,1j,-1,-1j,.5-.25j):
            den = 1+abs(b)**2+2*(m*b).real
            y = (m*(1+abs(b)**2)+b*h+b.conjugate())/den
            r = [(1+(y*cmath.exp(-2j*pi*k/3)).real)/3 for k in range(3)]
            p = (dark+q*abs(b)**2+2*(z*b).real)/den
            out = (p/2,r[1]/2,r[2]/2,(1-p+r[0])/2)
            need(min(out)>-1.e-12 and abs(sum(out)-1)<1.e-12)
            y0 = 2+4*sum(out[k]*(cmath.exp(2j*pi*k/3)-1) for k in (1,2))
            alpha, beta = h-m*m,1-abs(m)**2
            c0 = (alpha.conjugate()*(y0-m)-beta*(y0-m).conjugate())/(abs(alpha)**2-beta**2)
            b0 = (2*out[0]-dark-2*((z-dark*m)*c0).real)/(q-dark)
            need(abs(c0-b/den)+abs(b0-abs(b)**2/den) < 2.e-12)
        answer.extend([q,z.real,z.imag,abs(m),abs(h),.5+(q-dark)/4])
    return answer


print("M 40 U 2000")
old = trial(36)
new = trial(54)
need(max(abs(x-y) for x,y in zip(old,new)) < 2.e-8)
print("dark %.10f" % new[0])
for i,name in enumerate(("temporal","spatial")):
    print(name,"q z.real z.imag abs(m1) abs(m2) success")
    print(*(f"{v:.10f}" for v in new[1+6*i:7+6*i]))
print("coherent inverse checks",24)
