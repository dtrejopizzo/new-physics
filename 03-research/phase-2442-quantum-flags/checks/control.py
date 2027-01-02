from fractions import Fraction as F
for i in range(20):
    t=F(i,20)
    z=t*t/(1-t*t)
    for j in range(-20,21):
        r=F(j,20)
        assert (1/(1+t*r)+1/(1-t*r))/(2*(1+z))==1/(1+z*(1-r*r))
for i in range(1,100):
    u=F(i,100)
    c,v=(1-u*u)/(1+u*u),2*u/(1+u*u)
    assert v**4+c*c*v*v==1-c*c
    assert (1-c*c)/2>0
assert F(1,14)-F(1,16)==F(1,112)
print("820 reciprocal identities, 99 pure flag cases and exponent gap passed")
