from fractions import Fraction as F
from itertools import product
def law(eta,d,c,e,r):
    p=eta+(1-eta)*d
    t=eta**2/p
    y=c+(1-c)*p**4
    D=max(r*r,e,1-eta/p)
    return [t*r**6,t**2*r**4/D if D else 0,t**3*r**2,eta**8/y]
grid=[F(1,2**j) for j in (1,2,4,8)]
z=[F(0)]+grid
for eta,d,c,e,r in product(grid,z,z,z,z):
    p=eta+(1-eta)*d
    q=(1-c)*(1-p)
    assert q/((1-c)*(1-d))==1-eta
    assert (1-c)*p*(1-p)/q==p
    b=law(eta,d,c,e,r)
    assert max(b)<=eta**2/p
    if not c:
        assert b[2]<=max(b[1],b[3])
    if c>=p**4:
        assert eta**8/(c+(1-c)*p**4)>=eta**8/(2*c)
print('2500 guard, scale and floor checks OK')
for j in (4,8,12):
    a=F(1,2**j)
    f=F(1,4)
    x=law(a,f,0,f,a)
    y=law(a,0,f,f,a)
    assert max(y)==y[2]==a**5
    assert a**8<=max(x)<=256*a**8
    print('eta',a,'common / independent scale ratio',max(y)/max(x))
