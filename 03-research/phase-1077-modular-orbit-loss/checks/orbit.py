from fractions import Fraction as F
for n in (2,8,64,512):
    z=F(1,n)
    p=(2+z)/4
    assert p*(1-p)==(4-z*z)/16
    assert 2*z/(1-z)<=4*z
    for j in range(-n,n):
        assert (j+2)-(j+1)>=1
    print(n,p*(1-p),2*z)
assert (1-F(1,2)**2/6)**2>F(1,2)
