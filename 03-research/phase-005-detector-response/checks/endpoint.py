"""Deterministic rational bounds for the unit-aperture endpoints and plane overlap."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

P = F("3.1415926535897932384626433832795028841971")
DP = F(1, 10**40)
N, SCALE = 70, 10**44
PANELS = 128
TAIL, RAW = F(1, 10**14), F(1, 10**30)
TMAX = F(13,50)
PLACE = 10**12


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def constants():
    def atan(n):
        a = sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(40))
        return a,a+F(1,81*n**81)
    a,b = atan(5)
    c,d = atan(239)
    require(P < 16*a-4*d < 16*b-4*c < P+DP, "Machin")
    require(sum((2*P*TMAX)**k/factorial(k) for k in range(10))>5, "shift domain")
    require(2*TMAX*F(2,3)<F(1,2), "Cauchy")
    err = DP*F(3,2) + F(5**70,factorial(70))
    for r,mult,rounding,budget in (
            (7,2,N+1,RAW), (14,8,4*2**(N+1),TAIL)):
        bound = (mult*(err+r*DP/3)*3**r + F(rounding,SCALE)
                 + F(mult*r**(N+1),factorial(N+1))/(1-F(r,N+2)))
        require(bound < budget, "tail estimate")


def raw(j):
    # Rational forward coefficients of (-i y)^n, floored to SCALE.
    cos = [(-1)**k*(P*j/2)**(2*k)/factorial(2*k) for k in range(35)]
    moments = [sum(t*F(2,i+2*k+1) for k,t in enumerate(cos))
               if i%2 == 0 else F(0) for i in range(N+1)]
    out = []
    for n in range(N+1):
        a = P**n/factorial(n)*sum(comb(n,k)*F(21,20)**(n-k)*moments[k]
                                  for k in range(n+1))
        out.append(a*SCALE//1)
    return out


def endpoint(c):
    # Real and imaginary coefficients of n! times the translated monomial.
    r0,i0 = [0]*(N+1),[0]*(N+1)
    r,i = [1]+[0]*N,[0]*(N+1)
    a,b = [0]*(N+1),[0]*(N+1)
    for n in range(N+1):
        u = c[n]*(factorial(N)//factorial(n))
        for j in range(n+1):
            a[j] += u*r[j]
            b[j] += u*i[j]
        r1 = [i[j]-n*n*r0[j]-(2*r[j-1] if j else 0) for j in range(N+1)]
        i1 = [-r[j]-n*n*i0[j]-(2*i[j-1] if j else 0) for j in range(N+1)]
        r0,i0,r,i = r,i,r1,i1
    return a,b


def horner(values,left,right,den):
    # Entire interval of the argument is nonnegative.
    lo = hi = values[-1]
    scale = 1
    for c in reversed(values[:-1]):
        scale *= den
        lo = c*scale + lo*(left if lo>=0 else right)
        hi = c*scale + hi*(right if hi>=0 else left)
    d = scale*factorial(N)*SCALE
    return F(lo,d),F(hi,d)


def square(x):
    a,b = x
    return max(a,-b,0)**2, max(abs(a),abs(b))**2


def root(x,places=10**25):
    require(x[0]>=0, "sqrt")
    y,z = [isqrt(v.numerator*places**2//v.denominator) for v in x]
    return F(y,places),F(z+1,places)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[1],-a[0]


def mul(a,b):
    vals = [u*v for u in a for v in b]
    return min(vals),max(vals)


def divide(a,b):
    require(b[0]>0, "denominator")
    return mul(a,(1/b[1],1/b[0]))


def fmt(n):
    return ("-" if n<0 else "")+str(abs(n)//PLACE)+"."+str(abs(n)%PLACE).zfill(12)


def report(label,x):
    print(label,"["+fmt(x[0]*PLACE//1)+", "+fmt(-((-x[1]*PLACE)//1))+"]")


def certify_endpoint(c):
    r,i = endpoint(c)
    def modulus(k,l):
        a,b = [horner(v,13*k,13*l,50*PANELS) for v in (r,i)]
        return add(root(add(square(a),square(b))),(-TAIL,TAIL))
    zero = modulus(0,0)
    require(zero[0]<=4/(3*(P+DP))<=4/(3*P)<=zero[1], "zero shift")
    report("modulus at zero",zero)
    pieces = [modulus(k,k+1) for k in range(PANELS)]
    low = min(x[0] for x in pieces)
    require(low>F(1,10**8), "uniform endpoint margin")
    print("closed panels",len(pieces))
    print("uniform lower bound for edge factor modulus",fmt(low*PLACE//1))


def entries(a,b):
    total = [F(0),F(0)]
    for j in range(0,2*N+1,2):
        left,right = max(0,j-N),min(N,j)
        for conj in range(2):
            v = sum((-1)**(conj*k)*a[k]*b[j-k] for k in range(left,right+1))
            total[conj] += F((-1)**(j//2)*v,(j+1)*SCALE**2)
    return [(x-3*RAW,x+3*RAW) for x in total]


def certify_overlap(a,b):
    (x,u,y),(r,t,s) = zip(entries(a,a),entries(a,b),entries(b,b))
    gram = add(mul(r,s),neg(square(t)))
    trace = divide(add(add(mul(x,s),mul(y,r)),neg(mul((2,2),mul(u,t)))),gram)
    det = divide(add(mul(x,y),neg(square(u))),gram)
    # Sum of absolute eigenvalues squared is trace^2+4*max(-det,0).
    correction = (4*max(0,-det[1]),4*max(0,-det[0]))
    sigmas = root(add(square(trace),correction))
    require(sigmas[1]-sigmas[0]<F(1,10**9), "overlap precision")
    report("signal d",root(gram))
    report("signed trace",trace)
    report("signed determinant",det)
    report("overlap singular value sum",sigmas)
    report("real-plane trace cap",add((1,1),mul((F(1,2),F(1,2)),sigmas)))


if __name__ == "__main__":
    constants()
    a,b = raw(1),raw(3)
    certify_endpoint(a)
    certify_overlap(a,b)
