from fractions import Fraction as F
from math import comb
pi=F(22,7)
eta=1-F(1,10**14)
tail=(24*pi/160)**48
assert tail<F(1,10**15)
assert 2**48<=49*comb(48,24)
# Normalized time x=t/D, b=sqrt(D) u(t)
a=pi/8
small=7*a**24*10**7
der=7*24*pi*a**23*10**7
assert small<20 and der+small**3/2<12000
assert 49*8<20**2
assert 24*8*20+20**3/2<12000
assert 7*24*pi*2+20**3/2<12000
assert 1-eta*(1-tail)<F(11,10**15)
N=100000
tv=2*N*F(11,10**15)
bias=2*N*F(3,10)**2*tv
risk=F(3299991,10**6)+bias
joint=F(961118,10**6)-tv
size=F(49,1000)+F(1125,10**9)+tv
assert risk<F(3326019,10**6) and joint>F(95,100) and size<F(5,100)
# Endpoint conditional bound carried from HW2191H using its event probability
cond=F(3324916,10**6)+(bias+F(3324916,10**6)*tv)/joint
assert cond<F(3326019,10**6)
for i in range(101):
    d=F(i,100)
    x=min(d,F(1,2))
    target=max(x*x,(x-d)**2+d*(1-d))
    assert target==(d*(1-d) if d<=F(1,2) else F(1,4))
    for j in range(101):
        z=F(j,100)
        assert max(z*z,(z-d)**2+d*(1-d))>=target
        assert max(z,d+(1-2*d)*z)>=x
print('effect grid checks',101**2)
print('tail upper in attounits',int(tail*10**18)+1)
print('whole record TV ceiling',tv)
print('size ceiling, joint power floor',size,joint)
print('risk and joint conditional ceiling millionths',int(risk*10**6)+1,int(cond*10**6)+1)
