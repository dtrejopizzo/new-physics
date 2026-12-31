from fractions import Fraction as F
from math import factorial
N=100000
B=32
def pos(t):
    return sum(t**i/factorial(i) for i in range(60))
def up(x):
    return -(-x*10**12//1)
def budget(t):
    a=F(198,100)
    u=1/pos(t)
    C=((1+u*u)/2)**16
    first=u*C*((N+2*B)/t**16+4*N*((t*t+a*a)**-8+(1+F(2,15))/(2*a)**16))
    rest=N*C*u*u/(1-u)*(2+16*t/a)/(2*t)**16
    return 4*F(8,5)**2*(first+rest)
for t in [F(9,4),F(2),F(39,20),F(19,10),F(37,20),F(9,5)]:
    D=budget(t)
    joint=F(8971910722,10**12)+4*D
    sep=F(1234628247050,10**12)-4*D
    print('beta',t,'TV and joint upper, separate lower in trillionths',up(D),up(joint),-up(-sep))
    if t==F(19,10):
        assert D<F(117,10**6) and joint<F(1,100) and sep>1
    if t==F(37,20):
        assert joint<F(1,100) and sep>1
    if t==F(9,5):
        assert joint>F(1,100)
assert F(2)-F(6,100)/F(314,100)>=F(198,100)
# Two successive rotations of the same bath mode with fresh ports
def rows(c,s):
    return [[s,0],[s*c,0]]
r=rows(F(3,5),F(4,5))
assert sum(x*x for x,y in r)==1-F(3,5)**4
assert rows(0,1)==[[1,0],[0,0]]
