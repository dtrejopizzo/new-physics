from fractions import Fraction as F
for r in (F(1,4),F(1,8),F(1,16)):
    print('visibility floor',r,'known',1/r**2,'two delays',1/r**4,'one Gaussian delay',1/r**8)
    for j in range(1,33):
        u=F(j,64)
        a=1+u
        l=F(3,2)*r
        for power in (1,2):
            t=l/a**power
            if u<=F(1,8):
                assert r<=t<=2*r
            assert a*a*t**(3-power)==l**(3-power)
        for k in range(2,33):
            assert (k-1)*l**k<=l*l
            assert abs(a*a*(l/a**2)**k-l**k)<=2*u*l*l
            assert (F(1,2)/a)**2*a*a*l**k==F(1,4)*l**k
        assert abs((l/a**2)**4-l**4)<=8*u*l**4
