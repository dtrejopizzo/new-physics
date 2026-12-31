from fractions import Fraction as F
lo,hi=F(314,100),F(22,7)
u=F(76,1000)
assert F(1,175)<u*u
assert 16/hi**3*F(25,36)-u>F(28,100)
assert 16/lo**3+u<F(60,100)
assert (1-16/lo**3)/2-u>F(16,100)
assert F(1,175)/(9*lo)<F(1,4000)
assert F(14,100)*F(16,100)>F(1,50)
assert F(139,1000)*F(159,1000)-F(3,40000)>F(1,50)
assert u+F(1,100)/lo+hi**2/1600+F(1,4000)<F(9,100)
for j,b in [(1,F(72,100)),(2,F(33,100))]:
    assert 2*j*lo/((j*lo)**2-1)<b
b2=4*F(4,25)*F(21,25)*(F(72,100)*F(33,100)/(175*3*lo))**2
for mu,cap,risk in [(F(1,50),F(34,100),F(24,100)),(F(11,100),F(15,100),F(31,100))]:
    tv2=200000*b2/mu
    assert tv2<cap**2
    assert F(84,625)*(1-cap)**2>risk**2
    print('spectral floor',mu,'TV squared below',tv2,'risk above',risk)
