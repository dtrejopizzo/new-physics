from fractions import Fraction as F
# g=sqrt(8/3) sin^2(pi t), linewidth 16
assert F(8,3)*F(3,8)==1
assert F(8,3)*(F(22,7))**2<36
assert 4*F(8,3)*F(22,7)**4<34**2
assert F(8,3)*F(4,5)/32<F(27,100)**2
assert F(1,5)-F(8,3)*F(4,5)/32>F(36,100)**2
assert F(4,5)/32<F(16,100)**2
assert F(16,100)*(6+16*2)<F(61,10)
assert F(16,100)*(34+16*6)<21
assert F(61,10)/F(36,100)<17
assert F(61,10)*F(27,100)/F(36,100)<5
assert (21+17*5)/F(36,100)<300
for capture in [F(4,5)]:
    for transmit in [F(4,5),F(1)]:
        for detector in [F(4,5),F(1)]:
            r=capture*transmit
            A2=detector**2*r/4
            trace=detector*F(3,4)*(1+r)
            total=2*trace-detector**2*r
            arm=total/(25000*A2)
            bound=16*arm
            print('transmission',transmit,'capture',capture,'detector',detector,'risk <=',bound)
            assert bound<=F(974,100000)
assert 4*25000==100000
