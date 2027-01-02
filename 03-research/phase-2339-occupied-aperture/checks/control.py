from fractions import Fraction as F
w=10**6
assert w**4<2**80
assert (16*81)**3 < 47**2*w
assert 2*(F(8,w**7)+9+4*47)<400
assert 8*24*(4+40320*4**8)<w**5
assert F(1415,1000)**2>2
assert 1+7*400*F(1415,1000)+9<4000
gap=F(3,8)*(F(7,10)*(1-F(22,112)**2/2)-F(5,24))-F(16000,w)-F(1,8)
assert gap>F(38,1000)
print("guard, thermal trace, root distance OK; score gap at least",gap)
