from fractions import Fraction as F
assert 64*10*25000<=4000**2
assert F(3,24999)<F(121,1000000)
assert F(1,6)-2*F(121,1000000)>F(1,7)
assert F(10,246)<F(1,8)
assert 8*64**2==32768 and (24*7)**2==28224
assert 4*sum(range(10))+10==190
print("lower divisor 32768, upper multiplier 28224, density phases <=190")
