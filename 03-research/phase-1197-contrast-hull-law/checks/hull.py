from fractions import Fraction as F
c,d=F(3,5),F(4,5)
assert c*c+d*d==1
for z in (F(0),d):
    L=1+z
    S=d+1+L
    a,b,f=d/S,1/S,1/S
    g=z/S
    assert a+b+f+g==1
    assert L*d>c*c
    for r in (F(0),F(1,2),F(1)):
        val=(1-c*c*r*r)/a+1/b+r*r/f
        if g:
            val+=r*r*d*d/g
        assert val<=S*S
    risk=S*S/(4*c*c)
    assert risk==(9 if g else F(49,9))
    print('radial reference weight',g,'normalized cost at survival one',risk)
# Illustrate equivariant normalization with symmetric angular errors.
for w in (F(0),F(1,100),F(1)):
    ec=1-w+w*c
    es2=w*d*d
    A=ec+es2
    assert A==1+w*c*(1-c)
    assert (ec+es2)/A==1
print('symmetric mixture normalization OK')
