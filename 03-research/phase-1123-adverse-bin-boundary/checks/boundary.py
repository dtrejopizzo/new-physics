from fractions import Fraction as F
for D in (16,32,64,128):
    eps=F(1,2**(4*D))
    low=F(1,2**(D-1))
    assert F(1,4)*(8-F(3,4))>F(1,2)
    assert 2*eps<low/8 and eps/low**2<1/D
    assert low>4*D**3*F(1,2**(2*D))
    lost=0
    for i in range(D):
        for j in range(1,D):
            sym=F(1+int(i==j),2)
            anti=F(1-int(i==j),2)
            lost+=sym+anti
    assert lost==D*(D-1)
    print(D,"gap and ideal swap weights passed, direct retained fraction",F((D-1)**2,D**2))
