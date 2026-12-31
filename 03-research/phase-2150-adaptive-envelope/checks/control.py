from math import isqrt
from fractions import Fraction as Q
D=10**15
N=99600
R=56234132519034
assert 100000*R**4<D**4<100000*(R+1)**4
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
            return 3*D-ceilroot(N*j*(t*t-z*z)*M*D*M*D,(M*D-R*(k+1))*(10**9*M*D+j*R*(k+1)))
        def update(g):
            return (3*M*D*k**2*(k+1)*y+(b-a)*R*(k+1)*g)//(3*M*D*b)
        g=force(0)
        assert g>0
        z=k**2*y//(k+1)**2
        y=update(force(z))
        if y>t:
            return k+1
    return 0
for j,t,risk in [(337543940,14508,194149972),(384759805,13741,169630405)]:
    hits=[barrier(j,t,m) for m in (5000,20000,40000)]
    assert all(hits)
    upper=Q(risk,10**12)
    extra=4*Q(R+1,D)**2*Q(2,100000)
    lower=Q(t,10**6)**2
    print(j,t,hits,'savings lower ppm robust and stressed',*[int((1-u/lower)*10**6) for u in (upper,upper+extra)])
    assert upper+extra<lower*(Q(9,10) if j==384759805 else Q(93,100))
