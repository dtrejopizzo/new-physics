from fractions import Fraction as Q
p=Q(1,4)
a=Q(3,4)
for d in range(1,129):
    m=d*d
    f=p*p/(12*d*m)
    assert 2*f*2*d*m==Q(1,48)
    for tails in (m,m+1,3*m):
        b=Q(m,4*tails)
        assert 2/(a-b)<=4
        for re,im in ((1,0),(0,1),(Q(3,5),Q(4,5))):
            assert re**2+im**2==1
            for z in (re,im):
                plus=f*(a*z-z*b)/2
                assert (plus-(-plus))/(a-b)==f*z
assert Q(4,3*4**8)<1
assert 8*16>12500*Q(1,128*48)**2
print('128 dimensions, branch subtraction, slope, leakage and shot constants OK')
