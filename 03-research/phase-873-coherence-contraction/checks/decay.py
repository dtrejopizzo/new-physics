from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
c,C=bracket(6145,0)
_,initial=bracket(503,0)
for P in (502,600,650,680,700):
    _,path=bracket((P-1+1)//2+1,0)
    gap=(c*(1-path))**2/16
    # (1-gap)^n <= 1/(1+n*gap)
    square=C*initial/(1+99999*gap)
    low=100000*(1-square)
    print(P,'scaled risk lower millionths',int(low*10**6))
    if P<=502: assert low>F('3.94')
