from fractions import Fraction as F
from itertools import product
k=F(94,100)
f=F(1,1000)
g=1-(1-k)*f
t=k/g
assert t*g==k and 1-g==(1-k)*f
assert t<F(941,1000)
for d in range(1,10):
    s=F(0)
    for flags in product((0,1),repeat=d):
        if flags[0] and not any(flags[1:]):
            s+=t**sum(flags)*(1-t)**(d-sum(flags))
    assert s==t*(1-t)**(d-1)
for i in range(101):
    q=F(i,100)
    for j in range(101):
        x=F(j,100)
        # Sum over two directions, squared normalized Bloch length q, fraction x in plane
        energy=2*(1-q)+q*x
        assert 2-energy==q*(2-x)
target=F(1627234,10**6)
crit=2-target/t
print('tau, required weighted loss, routed ceiling',t,crit,3*t/2)
assert F(268,1000)<crit<F(27,100)
assert t*(2-F(27,100))<target
assert 2*k-k*(1-k)/2>target
