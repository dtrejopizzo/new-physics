from fractions import Fraction as F
e=F(4,5)
for s in (F(0),F(992,1000),F(993,1000),F(1)):
    q=e**2/2*(e/2+(2*e-2*e**2*s**2)/4)
    assert q==e**3*(2-e*s*s)/4
    r=(e**3*s*s/8)**2/q/(e**4/16)
    assert (r>1)==(s>=F(993,1000))
    print(s,q,r)
assert r==F(25,24)
assert sum(F(x,2) for x in (-1,1))==0
