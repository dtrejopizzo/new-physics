from fractions import Fraction as F
n=50000
p=F(65,1000)
d=F(84,100)
a=d/(1+d)
r=(1-d)/(1+d)
w=F(98,100)
floor=F(895,1000)
v=(24*(1+r*r)/(1-p)+2*a*a*(1-d)/(p*w*w))/n
assert v<F(234,10000)**2
assert (1-floor)**2*(1-w)/(w*n)<F(7,100000)**2
threshold=n*p*w*(1-floor)/(2*a)
mu=n*p*(1-d)/2
assert threshold*F(1,3)-mu*F(2,5)>17
risk=(F(2507,100000)/(floor*F(99,100)**4))**2+F(1,2**17)
print('bound',risk,'threshold',threshold,'mean cap',mu)
assert risk<F(87,100000)
