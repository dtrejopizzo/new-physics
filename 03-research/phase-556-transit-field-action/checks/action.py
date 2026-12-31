from fractions import Fraction as F
amp=F(4,10**8)
pi=F(22,7)
# integral of temporal sin^2 over width 2 is one
action=((4*33+2*pi)*amp+2*amp**2)/64
assert action<F(1,10**7)
assert F(3,10**6)+4*(F(1,10**7)+2*F(4,10**8))<F(4,10**6)
assert F(638,10**6)+F(38,10**7)<F(642,10**6)
assert F(314,100)*20>1
print('single signal action upper',action)
print('extra pair probability ppb cap',720)
