from fractions import Fraction as Q
for j in range(742,1000):
    l=Q(j,1000)
    k=(1+2*l)/12
    assert k/l<Q(3,10)
    assert 1-Q(36,100)/l**2>0
    H=(1/k-1)/9
    Z=4*H/(9*H+1)
    F=Q(2,5)+Q(20,27)*(l-Q(1,10))**2
    assert F-2*Z==(20*l*l-11)/27>0
    for m in (1,2,5,10):
        t=Q(1,m)
        assert (1+t/l)*(l-t)==l-t*t/l
print('258 exact coefficient checks and 1032 radial cancellations OK')
