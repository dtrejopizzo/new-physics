from math import isqrt
from fractions import Fraction as Q
D=10**15
N=100000
R=56234132519034
assert N*R**4<D**4<N*(R+1)**4
def ceilroot(a,b):
    return isqrt(a//b)+1
def barrier(j,t,M):
    # physical RMS and inward bias in units of 1/D
    t*=D//10**6
    y=0
    for k in range(M):
        a=k**3
        b=(k+1)**3
        def force(z):
            return 3*D-ceilroot(N*j*(t*t-z*z)*M*D,10**9*(M*D-R*(k+1)))
        def update(g):
            return (3*M*D*k**2*(k+1)*y+(b-a)*R*(k+1)*g)//(3*M*D*b)
        g=force(0)
        assert g>0
        z=k**2*y//(k+1)**2
        y=update(force(z))
        if y>t:
            return k+1
    return 0
for e,j,f,t,old in [(4,131715688,17796898,20760,18786),(9,337543940,47279526,14410,13975),(10,384759805,54531475,13640,13310)]:
    assert t>old
    r=Q(R,D)
    # bound both denominator terms separately
    low=9/(84240*Q(f,10**8)/(1-(r+Q(1,D))**2/3)+9/r**2)
    high=9/(84240*Q(f,10**8)/(1-r**2/3)+9/(r+Q(1,D))**2)
    hits=[barrier(j,t,m) for m in (10000,20000)]
    assert all(hits)
    assert (low>Q(t,10**6)**2 if e!=10 else high<Q(t,10**6)**2)
    print(e,t,hits,isqrt(int(low*10**12)),isqrt(int(high*10**12))+1)
    assert 648**4<5616**3
    noisy=low+Q(3*648,5616*84240)
    assert noisy>Q(t,10**6)**2
    print('raw with pointer floor',isqrt(int(noisy*10**12)))
