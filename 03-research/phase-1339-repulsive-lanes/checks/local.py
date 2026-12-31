from fractions import Fraction as F
assert 105*30**4 < 9900**2
assert F(11,7)*F(9,16)*9900 < 9000
u=(F(89,4*75000)+F(10,4*25000))/4
l=F(602111,632421110)
assert u<F(1,100)**2 and l>F(30,1000)**2
assert 317**2>100000 and 448**2>200000
e=F(18000,50000**2)
a=F(1,100)+317*e
b=F(30,1000)-448*e
assert b>2*a>0
print('ideal upper',u,'Coulomb upper',a*a,'one-lane lower',b*b,'risk factor',b*b/(a*a))
