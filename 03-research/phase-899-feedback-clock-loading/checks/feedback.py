from fractions import Fraction as F
n=1800
r=F(66,100)
assert (2*n)**2 < 4432**2*r
assert F(165,1000)**4 > F(3,4096)
assert 53**2*r>n
for x in (1,43):
    assert 4*53*(F(165,1000)*x+F(1,4))**2/x < 270
assert (4*n)**2*3 < (196*64)**2
assert 4*F(4395,2)<8800-8
L=F(97,100)*F(999,1000)**2*(1-16*(F(2,990)+F(2,100000)))*F(4,5)*F(899,1000)*F(3,4)
score=L-(1800*270+3000*196+2*256+F(17*97001,2))/80000000
assert score>F(48,100)
print('mean lower',score,'fine levels',19401)
