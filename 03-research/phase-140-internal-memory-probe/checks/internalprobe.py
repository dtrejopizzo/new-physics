from fractions import Fraction as F
g=F(95,100)
v=F(24,45000)+(1-g*g)/4500
assert v<F(236,10000)**2
assert F(4,25)/22500<F(27,10000)**2
assert 2*5000*(F(96,100)-F(9,10))**2==36
risk=(F(263,10000)/(g*F(99,100)**4))**2+F(1,2**36)
print('internal probe risk below',risk)
assert risk<F(84,100000)
