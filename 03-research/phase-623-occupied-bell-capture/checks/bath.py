from fractions import Fraction as F
from math import factorial
eta=F(19,20)
l=F(1,256)**2
p=eta*(1-l)
for q in (F(0),l/2,l):
    r=eta*q
    exact=((p+r)*(1-r),r*(1-p-r),(1-p-r)*(1-r),(p+r)*r)
    assert sum(exact)==1 and exact[0]-exact[1]==p
    print('leak',q,'wrong',exact[1])
assert p*p/2-F(1,2000)>F(9,20)
e=F(4,25)
assert F(10,7)/10+F(8,900)+8*l/p<e-e**3/6
r=1-e*e/2
bell=p*p*F(141,100)*(r*r+F(49,50)*(1-F(36,100)**2/2)*r-e*e/2)-F(4,1000)
assert bell>F(23,10)
dc=(F(1,20)+F(1,1000)+l+F(1,5)*(1-r))/eta
assert 2*dc/F(24,25)<F(12,100)
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(42))
assert 4*tail(125)+16*tail(F(25,2))+3*tail(F(125,8))<F(1,10000)
print('Bell > 2.30, phase error < 0.12, tail < 1/10000')
