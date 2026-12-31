from fractions import Fraction as F
assert 3*30**2<52**2 and 105*40**4<16400**2
assert 3*15**2+F(1,4)<27**2
assert F(3,8)*16400*F(22,7)<20000
L=75000
error=F(20000,L**2)+F(72,L**3)
a=F(1,100)+2*317*error
b=F(3,100)-2*448*error
assert b>2*a>0
assert 3*L**3//2>600000000000000
print('state error',error,'risk ratio floor',b*b/(a*a),'time above',3*L**3//2)
