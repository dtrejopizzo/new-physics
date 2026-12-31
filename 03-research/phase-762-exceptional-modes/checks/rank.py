from fractions import Fraction as F
M=100000
a=F('.2')
t=F('.12')
p=F('.00001')
eff=t+F('.02')+40*12*p
risk=4/(M*eff*(1+1/(1-2*a*a))+2*F(22,7)**2/a**2)
print('effective fraction, floor',eff,risk)
assert risk>F('.000129')
assert 1-(1-p)**M>F('.63')
L=1-F('.89')**6
assert L>F('.493')
# full-support rank-one projector in m delocalized signal directions
for m in (1,2,7,113,100000):
    r=F(1,m)
    cross=(m-1)*r*r
    assert r*r+cross==r
    assert (2*r+r*r+2*cross)<=4*r
    print(m,m*r,m*r*r)
