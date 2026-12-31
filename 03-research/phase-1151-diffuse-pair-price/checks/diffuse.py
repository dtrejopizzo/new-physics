from fractions import Fraction as Q
for d in (128,256,512,1024):
    m=d*d
    k=m+d+3
    for power in (3,4):
        t=Q(1,d**power)
        eta=(k+1)*t
        peak=2*t
        u2=d*t*t*(1+Q(3,k))
        assert u2<=d*peak**2
        budget=(eta*peak+d*u2)/t
        floor=(m+d)*(m+d-1)*t/2
        assert budget<=Q(6,d**(power-2))
        if power==3:
            assert floor>d/2 and eta**2/t>d
        else:
            assert 1<eta**2/t<1+Q(4,d)
        delta=128*t
        n=m//(delta*delta)
        assert m-1<n*delta**2<=m
        print(d,power,budget,floor)
assert Q(4,39)/2==Q(2,39)
