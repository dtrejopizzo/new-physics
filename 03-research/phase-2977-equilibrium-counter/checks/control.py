from fractions import Fraction as Q
for i in range(101):
    r=Q(i,100)
    x=1-r*r
    assert Q(8,3)-x*(2+6/(9-4*r*r))==r*r*(64-24*r*r)/(3*(9-4*r*r))
    if x:
        for a in [0,2,2-2*r,2+2*r]:
            assert x*x/(x+a)<=x/(1+a)
eta=Q(997,1000)
assert 1-Q(4,1600)>eta
u=eta/8
info=sum(u*u/p for p in (u,u,Q(1,2)-u,Q(1,2)-u))
assert info==eta/(4-eta)
print('101 scalar checks, bounded aperture center trace',info)
