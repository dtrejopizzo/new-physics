from fractions import Fraction as F
for i in range(1,101):
    v=F(i,100)
    for j in range(1,51):
        a=F(j,100)
        if v<=F(1,2):
            h=1/(1-v*v)
            assert (1-v*v)*h==1
            speed=a*((1-v*v)*h*h-1)
            assert speed==a*v*v/(1-v*v)
        else:
            h=a/(1-a)
            assert a-(1-a)*h==0
            speed=a+(1-a)*h*h
            assert speed==a/(1-a)
        assert speed<=8*a*v*v
print('5000 scalar dilation checks')
for v in (F(1,5),F(1,2),F(1)):
    # Powers of i on four equally weighted phases. Rows index tag ket.
    for ket in range(2):
        for bra in range(2):
            exponent=ket-bra-1
            avg=(F(1,2) if ket==bra else v/2)*int(exponent%4==0)
            assert avg==(v/2 if (ket,bra)==(1,0) else 0)
print('transmitted-bypass cross block matched')
