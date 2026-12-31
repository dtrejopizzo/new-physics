from fractions import Fraction as F
p=F(7,100)
b=F(665,1000)
lo=2*F(495,1000)*F(505,1000)+F(99,100)**2/6
hi=F(2,3)
bias=max(b-lo,hi-b)/(20*b)
assert bias<F(13,100000)
v=(144*(F(1,6)+F(2,100)**2)/(1-p)+hi/(20*p*b*b))/50000
assert v<F(234,10000)**2
threshold=50000*p*b*F(8,100)
mu=50000*p*hi/20
assert threshold*F(6,13)-mu*F(3,5)>15
risk=(F(2513,100000)/(F(92,100)*F(99,100)**4))**2+F(1,2**20)
print('eligible lower',lo,'risk below',risk)
assert risk<F(83,100000)
