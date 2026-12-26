"""Two pairs of separate marginals, using the quadrature from nine.py."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("clocked comparison failed")


Q = 10**32
PI = 314159265358979323846264338327950


def atan_recip(n):
    r = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(26))
    return r, r+F(1, 53*n**53)


a, b = atan_recip(5)
c, d = atan_recip(239)
check(PI-1 < Q*(16*a-4*d) < Q*(16*b-4*c) < PI+1)


def sq(x):
    return isqrt(x*Q)


def cis(x):
    # Reduce to [-pi,pi] then alternate real and imaginary terms.
    x = (x+PI) % (2*PI)-PI
    t = r = Q
    s = 0
    for k in range(1, 57):
        t = t*x//(Q*k)
        if k % 4 == 0:
            r += t
        elif k % 4 == 1:
            s += t
        elif k % 4 == 2:
            r -= t
        else:
            s -= t
    return r, s


def rule(lower,upper,n=20,panels=400):
    length=upper-lower
    check(0<length<=2*Q)
    # Integrated Lagrange polynomials on 0,...,n, scaled to a panel.
    weights = []
    for j in range(n+1):
        a = [F(1)]
        for i in range(n+1):
            if i != j:
                b = [F(0)]*(len(a)+1)
                for k, z in enumerate(a):
                    b[k] -= z*i/(j-i)
                    b[k+1] += z/(j-i)
                a = b
        weights.append(sum(z*n**k/(k+1) for k,z in enumerate(a)))
    check(sum(weights) == 1 and sum(map(abs, weights)) < 1000)
    # disk .018, width .005, Cauchy bound 1e7
    err = 2*10**7*F(factorial(n), n**(n+1))*F(5,18)**(n+1)
    check(err < F("5e-14"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield lower+length*j//(n*panels), length*w//panels


def phi(u):
    return cis(PI*(u-105*Q//100)//(2*Q))[0]


def gram():
    # Features 2(cos, -sin) per phase difference. Center after integration.
    first=[0]*6
    second=[[0]*6 for _ in first]
    for u,w in rule(Q//20,41*Q//20):
        weight=w*phi(u)**2
        t=2*PI*u//Q
        x=-32*sq(u)
        row=[]
        for arg in (t,x,x-t):
            a,b=cis(arg)
            row.extend([2*a,-2*b])
        for i,v in enumerate(row):
            first[i]+=weight*v
            for j,s in enumerate(row):
                second[i][j]+=weight*v*s
    mean=[F(x,Q**4) for x in first]
    C=[[F(a,Q**5)-mean[i]*mean[j] for j,a in enumerate(row)]
       for i,row in enumerate(second)]
    print("mean",*("%.10f"%x for x in mean))
    floor=[]
    for i,row in enumerate(C):
        print("cov",*("%.10f"%x for x in row))
        floor.append(row[i]-sum(abs(x) for j,x in enumerate(row) if j!=i))
    print("row bound %.10f"%min(floor))
    check(min(floor)>F("1.70")+F("1e-7"))


def envelope(x,space):
    if space:
        return sq(2*x)*phi(x*x//Q)//Q
    return phi(x)


def shift(space):
    step=3*Q//40 if space else 3*Q//20
    lo,hi=Q//20,41*Q//20
    if space:
        lo,hi=sq(lo),sq(hi)
    sums=[0]*4
    for x,w in rule(lo,hi-step):
        y=x+step
        weight=w*envelope(x,space)*envelope(y,space)
        t=2*PI*(y*y-x*x)//Q**2 if space else 2*PI*step//Q
        z=-32*step if space else -32*(sq(y)-sq(x))
        for k,arg in enumerate((t,z)):
            a,b=cis(arg)
            sums[2*k]+=weight*(a-Q)
            sums[2*k+1]+=weight*b
    a,b,c,d=(F(x,Q**4) for x in sums)
    det=a*d-b*c
    print("space" if space else "time","columns",*("%.10f"%x for x in (a,b,c,d)),
          "det %.10f"%det)
    # The two signed row sums of the inverse are the dual norm tests.
    eps=F("1e-8")
    check(det>1)
    for h in (-1,1):
        n=(a+h*c)**2+(b+h*d)**2
        check(n<(F("1.40")*(det-eps)-eps)**2)


gram()
shift(False)
shift(True)
print("PASS")
