from fractions import Fraction as F
for b in (F(450,1000),F(451,1000)):
    p=F(1,4)+4*b**4
    m=F(1,2)-p
    a2=8*b**4
    assert a2+2*m*m==2*p*p
    if b==F(9,20):
        assert p*p+2*p<1
        print(b,'general upper below one')
    else:
        assert (1-p)**2>m*m and 2*(1-p)>1
        assert a2*(1-p)**2>((1-p)**2-m*m)**2
        print(b,'Bell lower above one')
