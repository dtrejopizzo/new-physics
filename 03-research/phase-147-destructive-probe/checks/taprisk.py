from fractions import Fraction as F
n=50000
p=F(7,100)
lo=F(495,1000)
hi=1-lo
floor=F(915,1000)
R=F(1,6)+F(2,100)**2
v=(144*R/(1-p)+F(1,20)/(p*lo))/n
assert v<F(235,10000)**2
assert (1-floor)**2*F(4,100)/(64*n*lo**2)<F(2,100000)**2
threshold=n*p*lo*(1-floor)
mu=n*p*hi/20
assert threshold*F(6,13)-mu*F(3,5)>14
risk=(F(2512,100000)/(floor*F(99,100)**4))**2+F(1,2**20)
assert F(27,10)**14>2**20
assert risk<F(83,100000)
print('threshold',threshold,'mean cap',mu,'risk below',risk)
