from fractions import Fraction as F
g=F(95,100)
d=F(99,100)**2
v=F(24,45000)+(1-g*g)/5000
assert v<F(236,10000)**2
assert F(4,25)/22500<F(27,10000)**2
risk=(F(263,10000)/(g*d*d))**2
print('pilot bound',risk,'slots',2*(45000+5000))
assert risk<F(84,100000)<F(87,100000)
