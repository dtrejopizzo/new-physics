from fractions import Fraction as F
B=749999
guard=15*(F(998,2000)-F(1001,16000))/2**20
a=F(2,10**7)
radius=F(32,1000)
shift=15*radius*a
assert guard-shift>F(61,10**7)
imbalance=F(8,10**15)
charge=4*2*F(22,7)*B*15*radius*imbalance
assert 2911+10**9*charge<3000
assert F(998,1000)*(65535-F(1,8))/2**20>F(62,1000)
lo=2*F(314,100)*B*15*a*F(62,1000)
hi=2*F(22,7)*B*15*a*2*radius
assert hi<1 and (lo-lo**3/6)/2-16*F(9,10**9)>F(37,100)
print('remaining guard turns',guard-shift)
print('extra ppb',charge*10**9)
print('equal drift witness gap above 37 percent')
