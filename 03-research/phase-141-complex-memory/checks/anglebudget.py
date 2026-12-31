from fractions import Fraction as F
m=1500
p=F(1,2**30)
a=F(95,100)
loss=F(1)
v=(1-a*a+2*loss/m+p)/4200+loss**2*(F(3,m*m)+F(4,m**3))+4*p
c=F(4,100)
s=c+c*c
f=c+7*c*c+6*c**3+c**4
q=(f+s*s)/4+F(98,256)*s*s
assert 4*q/21000 < F(17,10000)**2
assert v+F(24,42000)<F(245,10000)**2
risk=(F(262,10000)/(a*F(99,100)**4))**2+F(1,2**57)
assert risk<F(83,100000)
print('slots',2*(42000+8000),'risk below',risk)
