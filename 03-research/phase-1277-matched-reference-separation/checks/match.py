from fractions import Fraction as F
eta=F(1,10**12)
# 3.14 < pi < 22/7, also obtained in GP1276D
lo,hi=F(314,100),F(22,7)
k0,k1=[F(1,12)-1/(2*x*x) for x in (lo,hi)]
for t in [F(248,1000),F(252,1000)]:
    assert (1-t)*64*k1+t*(100+k1/16)<36+k0/4
    assert (1-t)*64*k0+t*(196+k0/16)>36+k1/4
    e=(1-t)/64+16*t
    def bounds(x):
        return ((1-eta)*x-F(108,10**6)/lo**2,(1-eta)*x+eta/1024)
    if t<F(1,4):
        assert bounds(e)[1]<bounds(4)[0]
    else:
        assert bounds(e)[0]>bounds(4)[1]
assert 8*16*hi**2<36**2
w=F(747,1000)
b=F(291,1000)
assert (1-eta)*F(748,1000)>w and 1/(16*w)<b*b
assert 4*F(69,16)**2>70
upper=(k1/4+484*(F(1,2**70)+eta))/16
lower=w*(F(1,2)-b)**2/(hi**2/16+8*(F(1,2)+b)**2)
assert upper<F(52,100000) and lower>F(57,10000)
assert lower>10*upper
print("Variance brackets and both energy signs passed")
print("A upper in millionths:",-((-upper*10**6)//1))
print("B lower in millionths:",lower*10**6//1)
print("Ratio lower in hundredths:",100*lower//upper)
