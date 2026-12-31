from fractions import Fraction as Q
a,b=Q(3,4),Q(1,4)
t2=a*b
w0=Q(2,3)
h2=Q(3,8)
assert b*b*h2*w0*(1-w0)/t2==Q(1,6)**2
U=1/(18*8*t2)
assert U==Q(1,27)
assert (1-w0-Q(1,6))**2/(4*U)==(4*t2-h2)/2
assert Q(3,18)+Q(4,3)==Q(3,2)
for j in (100,1000,10000):
    eps=Q(1,j)
    f=eps/18
    q=(b-f)/(1-f)
    assert (1-f)*q*(1-q)/t2==q/b
    for i in range(161):
        r2=eps*i/10
        w=(2*b/3-f)/((b-f)*(1-h2*r2))
        assert 0<w<1
        assert f/2+(1-f)*q*(1-h2*r2)*w/2==b/3
    v=1-eps
    F=(11-4*v+20*v*v)/27
    k=(1+2*v)/12
    Z=4*(1-k)/9
    R=F/2-Z
    B=(4*k*(1-k)*Z+4*k*(v-k)*R)/F**2
    K=6*t2*(1-v*v)*(2*R/(v*F))**2
    slope=K/(2*eps)-B/(1-2*eps)
    assert slope<0 and 1/(F*(1-2*eps))+16*eps*slope<1+3*eps/2
print('483 frame checks, radial cancellation, normalization and outer controls OK')
