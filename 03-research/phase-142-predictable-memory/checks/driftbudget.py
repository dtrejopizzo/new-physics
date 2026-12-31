from fractions import Fraction as F
n=50000
p=F(1,10)
w=F(99,100)
v=(24/(1-p)+F(1,10)/(p*w*w))/n
assert v<F(236,10000)**2
assert F(1,20)/99<F(51,100000)
c=F(1,25)
q=(c+7*c*c+6*c**3+c**4+(c+c*c)**2)/4+F(98,256)*(c+c*c)**2
assert 4*q/25000<F(16,10000)**2
assert F(8,100)*n*p*w/2==198
assert 198*F(2,5)-F(125,2)>16
risk=(F(2571,100000)/(F(92,100)*w**4))**2+F(1,2**16)
print('risk below',risk)
assert risk<F(87,100000)
