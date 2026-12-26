"""Exact arithmetic for TA14 examples. Independent floating screens for TA9-13."""
from fractions import Fraction as Q
from math import pi, sin, cos, exp, sqrt, fsum, gcd

def check(ok):
    if not ok:
        raise ArithmeticError("resolution control")

# Rational residues for all reduced ratios of denominator <= 120.
equal = split = 0
for q in range(3, 121):
    for p in range(1, (q+1)//2):
        if gcd(p,q) != 1:
            continue
        r = Q(p,q)
        if r >= Q(1,2):
            continue
        residues = [(k*(q-p)) % q for k in range(1,q+1)]
        far = max(min(z,q-z) for z in residues)
        if far == p:
            equal += 1
        else:
            check(far > p)
            split += 1
        check((far == p) == (q == 2*p+1))
print("reduced denominators through 120: equal",equal,"split",split)

a,d,k,eps = Q(3,4),Q(1,8),2,Q(1,40000)
check(1-a+d < k*a-1 < a-d)
check(40*k*k*(a/d)**3*eps < 1)
v = (1/(4*a*a)-eps/(4*d*d))/(1-eps)
# At z=1/8 the TA14 lower bound uses C = (1-cos(pi/8))^2/(pi/4)^2.
# 1-cos u >= u^2/2-u^4/24, pi in (3.1415,3.1416).
lo,hi=Q(31415,10000),Q(31416,10000)
c = (((lo/8)**2/2-(hi/8)**4/24)/(hi/4))**2
lower = (Q(1,4)+c)/(1+c)
check(Q(2569,10000) < lower < v < Q(4,9))
print("quarter variance in cell units: > 2569/10000 and <=",v,"< 4/9")
ratio=(1-Q(9,1512))/(1-Q(1,1512))
check(ratio == Q(1503,1511) and 2*(1+hi/2)**2 < 14)
check(Q(4,9)*ratio < v)
print("quarter refined upper bound",Q(4,9)*ratio,"ratio",ratio)
check(all(min((2*k)%3,(-2*k)%3)<=1 for k in range(1,4)))
print("third variance in cell units:",1/(4*Q(2,3)**2))
# h in joule seconds and exact charge in coulombs.
h,e = Q(662607015,10**42),Q(1602176634,10**28)
cell = h*10**16/e
print("100 ps cell in microelectronvolts: %.8f"%float(cell))
check(Q(41356,1000)<cell<Q(41358,1000))

def folded(s,n):
    # Compare the wrapped real density with its Fourier expansion.
    # s in cells, unit period, the displayed value uses a midpoint grid.
    total = 0.
    worst = 0.
    for j in range(n):
        x=(j+.5)/n-.5
        real = fsum(exp(-.5*((x+m)/s)**2) for m in range(-10,11))/(sqrt(2*pi)*s)
        dual = 1+2*fsum(exp(-2*(pi*s*m)**2)*cos(2*pi*m*x) for m in range(1,25))
        worst=max(worst,abs(real-dual))
        total+=abs(real-1)
    check(worst<1.e-12)
    return total/(2*n)

for s in (.1,.25,1/sqrt(12),.5,1.):
    x,y=folded(s,2048),folded(s,8192)
    check(abs(x-y)<1.e-6 and .5*exp(-2*(pi*s)**2)<=y<1)
    print("Gaussian sigma/cell %.8f folded TV %.10g %.10g"%(s,x,y))
# Check the ground-state comparison at R=1/2 by direct periodic cell sums.
alpha = 2-sqrt(2)
for boundary in ("periodic trial","Dirichlet ground"):
    n=512
    grid = [-pi+2*pi*(j+.5)/n for j in range(n)]
    if boundary.startswith("periodic"):
        f=[1+alpha*cos(x) for x in grid]
        fp=[-alpha*sin(x) for x in grid]
        expected=alpha/4
    else:
        f=[cos(x/2) for x in grid]
        fp=[-.5*sin(x/2) for x in grid]
        expected=.25
    norm=fsum(t*t for t in f)
    R=fsum(t*t*cos(x) for x,t in zip(grid,f))/norm
    V=fsum(t*t for t in fp)/norm
    check(abs(R-.5)<1.e-13 and abs(V-expected)<1.e-13)
    print("%s R %.6f derivative variance %.10f"%(boundary,R,V))
print("PASS")
