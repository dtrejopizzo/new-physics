from fractions import Fraction as Q
for k in (2,3,16,257,65536):
    for frac in (Q(1),Q(1,2),Q(1,100),Q(99,100)):
        a=frac/k
        e=1-k*a
        m=e+2*a
        assert m+(k-2)*a==1
        assert Q(k-k%2,k)>=Q(2,3)
        for j in (1,2,8,64,512):
            u=Q(1,j)
            d2=m*u*u
            if e<2*a or e<d2:
                assert d2*e/a<=2*d2 or d2*e<d2*d2
                continue
            p=max(a/m,u/4)
            t=u/16
            assert a<=p*m and p<=Q(1,4) and 4*t<=p
            assert m*(8*t)**2<=d2
            assert m*t*t/(9*p)>=min(m*u,d2*m/a)/2304
    print(k,Q(k-k%2,k),Q(1,2*k),k)
