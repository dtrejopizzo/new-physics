from fractions import Fraction as F
n=50000
p=F(8,100)
q=p*F(2,3)
w=F(98,100)
A=n*q*w/4
B=n*q/40
assert A/2-111*F(7,10)>248
assert 112*F(6,13)-B*F(3,5)>11
assert F(27,10)**11>50000
floor=1-F(222,1)/(n*q*w)
assert floor>F(915,1000)
v=(24/(1-p)+F(1,10)/(q*w))/n
assert v<F(237,10000)**2
assert (1-floor)**2*(1-w)/(w*n)<F(6,100000)**2
risk=(F(2536,100000)/(F(915,1000)*F(99,100)**4))**2+F(1,50000)
print('null mean floor',A,'alternative mean cap',B,'risk below',risk)
assert risk<F(86,100000)
