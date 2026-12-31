from fractions import Fraction as F
assert 2*F(39,41)**170 < F(1,2000)
assert F(1,60)*F(784,783)**2/256 < F(1,10000)
assert F(4,100*500**3) < F(4,10**10)
assert F(4,10**10)**2*200 < F(6,10**9)**2
assert F(720,721)*(1+F(8,10**7)) < 1
q = F(899,1000)
assert F(4,5)*q*F(998,1000)**2*(F(55,100)-F(8,200)/q) > F(36,100)
count = 2*339*1024
assert count == 694272 and count*2 == 2712*512
cost = 6000*4*F(6,10**9)
score = F(94,100)*F(999,1000)**2*(1-F(64,2001))*F(4,5)*q*F(3,4)*(1-F(94000,2*2000**2))-F(6000**2,256*20000**2)-F(12000,4*10**9)/q-cost
assert score > F(483,1000)
print('delay factors', count, 'score lower', score)
