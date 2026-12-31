from fractions import Fraction as Q
from math import isqrt
N=100000
n=15*5616
lo,hi=Q(31622,100),Q(31623,100)
assert lo**2<N<hi**2
assert Q(314,100)**2*4>39
def down(x):
    return isqrt(int(x*10**12))
for e,j,f in [(4,131715687,17796898),(9,337543939,47279526),(10,384759804,54531475)]:
    J,F=Q(j,10**9),Q(f,10**8)
    cap=N*J+39*lo
    def denom(k):
        return k*F/(1-1/(3*lo))+9*hi
    assert denom(n)<cap
    # First integer not excluded by the rounded comparison
    first=int((cap-9*hi)*(1-1/(3*lo))/F)+1
    assert denom(first-1)<cap<=denom(first)
    print(e,down(9/cap)+1,down(9/denom(n)),first,denom(N)<cap)
