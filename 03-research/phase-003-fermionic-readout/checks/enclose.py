"""Rational enclosure of the M9 success increment. Standard library only."""
from fractions import Fraction as F
from math import comb, factorial, isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def atan_bounds(n):
    t = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(40))
    return t, t + F(1,81*n**81)


P = F("3.1415926535897932384626433832795028841971")
GAMMA = F(21,20)
SCALE = 10**36
ERR = F(1,10**30)
DEG = 70


def constants():
    a,b = atan_bounds(5)
    c,d = atan_bounds(239)
    require(P < 16*a-4*d < 16*b-4*c < P+F(1,10**40))
    require(2*(F(5**70,factorial(70)) + 2*F(7**71,factorial(71)) +
               F(4,10**40)) + F(71,SCALE) < ERR)
    require(4*ERR + ERR*ERR + F(1,10**40) < 5*ERR)


def moment(k):
    return F(2,k+1) if k%2 == 0 else F(0)


def coefficients(kind):
    # Real factors of (-i y)^n, y=2t/T. The third mode is i y times carrier.
    if kind == 0:
        values = [0]+[-(P*GAMMA)**j/factorial(j) for j in range(DEG)]
    else:
        terms = [(-1)**j*(P*kind/2)**(2*j)/factorial(2*j) for j in range(35)]
        m = [sum(t*moment(i+2*j) for j,t in enumerate(terms)) for i in range(DEG+1)]
        values = [P**n/factorial(n) * sum(comb(n,i)*GAMMA**(n-i)*m[i] for i in range(n+1))
                  for n in range(DEG+1)]
    return [v*SCALE//1 for v in values]


def forms():
    coeff = [coefficients(k) for k in (1,3,0)]
    sums = [F(0)]*6
    for m in range(DEG+1):
        for n in range(DEG+1):
            k = (m-n)%4
            if k%2 == 0:
                g = (-1)**(k//2)*moment(m+n)/(2*SCALE**2)
                for idx,(r,s) in enumerate(((0,0),(0,1),(1,1))):
                    sums[idx] += coeff[r][m]*coeff[s][n]*g
                h = g/2
            else:
                # Integral of the antisymmetrized monomial quotient.
                a,b = sorted((m,n))
                val = sum(moment(b-1-j)*moment(a+j) for j in range(b-a))
                h = (1 if m>n else -1)*(-1 if k==1 else 1)*val/(8*P*SCALE**2)
            for j in range(3):
                sums[3+j] += coeff[2][m]*coeff[j][n]*h
    return [(s-5*ERR,s+5*ERR) for s in sums]


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def mul(x,y):
    v = [a*b for a in x for b in y]
    return min(v),max(v)


def scale(c,x):
    return mul((c,c),x)


def root(x):
    require(x[0]>0)
    a,b = [isqrt(t.numerator*SCALE**2//t.denominator) for t in x]
    return F(a,SCALE),F(b+1,SCALE)


def report(name,x):
    prec = 10**14
    a = x[0]*prec//1
    b = -((-x[1]*prec)//1)
    require(0 < a <= b < prec)
    print(f"{name} in [0.{a:014d}, 0.{b:014d}]")


def run():
    constants()
    a,b,c,u,v,w = forms()
    det = add(mul(a,c),scale(-1,mul(b,b)))
    d = root(det)
    num = add(add(mul(c,mul(u,u)),mul(a,mul(v,v))),scale(-2,mul(b,mul(u,v))))
    rho2 = scale(F(3,2),mul(num,(1/det[1],1/det[0])))
    sea = scale(3,w)
    twice = add(root(add(mul(sea,sea),scale(4,rho2))),scale(-1,sea))
    gap = scale(F(4,25),mul(d,twice))
    require(F("0.0014202") < gap[0] <= gap[1] < F("0.0014203"))
    require(gap[1]-gap[0] < F(1,10**10))
    report("d",d)
    report("rho",root(rho2))
    report("c",sea)
    report("success gain at eta=4/5",gap)


if __name__ == "__main__":
    run()
