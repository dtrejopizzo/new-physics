from fractions import Fraction as F
lo,hi=F(314,100),F(22,7)
eta=F(1,10**12)
k0,k1=[F(1,12)-1/(2*x*x) for x in (lo,hi)]
for t in (F(248,1000),F(252,1000)):
    assert (1-t)*64*k1+t*(100+k1/16)+F(1,10**8)<36+k0/4
    assert (1-t)*64*k0+t*(196+k0/16)-F(1,10**8)>36+k1/4
    e=(1-t)/64+16*t
    def bounds(x):
        return (1-eta)*x-F(432,10**6)/lo**2,(1-eta)*x+eta
    if t<F(1,4):
        assert bounds(e)[1]<bounds(4)[0]
    else:
        assert bounds(e)[0]>bounds(4)[1]
assert 256*eta/(1-eta)<F(1,10**8)
assert 32*(3*hi/64)**2<128/(3*hi)
assert (k1/4+484*(F(1,2**70)+eta))/16<F(512,10**6)
assert F(747,1000)*F(209,1000)**2/(hi**2/16+8*F(791,1000)**2)>F(58,10000)
for r in range(1,101):
    assert sum((i+1)**2*(j+1)**3 for i in range(r) for j in range(r-i))<=r**7
print("Variance, energy, performance margins and 100 convolution tail controls passed")
