from fractions import Fraction as Q
from math import isqrt
N=100000
D=10**12
r=Q(3162277660,10**12)
assert r*r*N<1<(r+Q(1,D))**2*N
for e,fu,t in [(4,17796898,20760),(9,47279526,14410),(10,54531475,13640)]:
    f=Q(fu,10**8)
    T=Q(t,10**6)**2
    for n in [84240,88752,96000,98400,99984]:
        m=n
        # bias along first coordinate retained in spherical average
        a=1-(r+Q(1,D))/3
        L=9/(n*f/a+9/r)
        # exact optimum of relaxed quadratic in three slopes
        c=a/(n*f)
        h=r/3
        # c*(x+2y)^2 + h*((1-x)^2+2*(1-y)^2) + P*x*x
        # eliminate y
        q=c*h/(2*c+h)
        assert L==9*q*h/(q+h)
        # q*(x+2)^2+h*(1-x)^2+P*x*x
        A=4*q+h
        B=(h-2*q)**2
        assert A>T
        P=B/(A-T)-q-h
        cap=P*n*f*f/27
        assert (cap>0)==(L<T)
        def floor_at(v):
            return A-B/(q+h+27*v/(n*f*f))
        assert floor_at(cap)==T
        # single batch V=100 lower bound including the pointer term
        print(e,n,isqrt(int(L*D)),(int(cap*10**6)+1) if cap>0 else 'none',
              isqrt(int(floor_at(Q(100,m))*D)))
