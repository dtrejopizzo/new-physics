from fractions import Fraction as F
from math import comb,factorial
assert 8*sum(comb(400,i)*24**(400-i) for i in range(3))*10**6 <104*25**400
assert 8*comb(11800,3)*F(1,50000)**3<F(18,1000)
k=1180
m=11400*F(96,100)*F(124,1000)
assert (m-k)**2/(2*m)>10
assert sum(F(10**i,factorial(i)) for i in range(25))>20000
t=F(42,100)
l=F(175,136)
b=F(655,100000)+F(5,2)*F(5,100)*F(26,1000)*400/k
v=(F(100,288)+F(400,128))*(1/l**2+F(5,100)**2)/k
root=F(28827,10**6)
assert ((1-t*F(180,175))*F(4,100))**2+t*t*v<root**2
risk=((root+t*b)**2+F(8,20000)*F(4,100)**2+F(104,10**6)*F(8,100)**2)/(1-F(12,100)**2)
assert risk<F(105,100000) and risk/F(982,1000)<F(107,100000)
score=F(3,8)*(F(85,100)*F(999,1000)**11*F(59,100)-F(15,10**6)-F(5,24)*((1+F(61,100)**2)/2+F(5,10000)))-F(24,100000)
assert score>F(132,1000)
assert 96*(11400*132-400*12)>100*11800*119
x=F(94400,8)*F(24,1000)**2
assert 1/sum(x**i/factorial(i) for i in range(25))+F(104,10**6)<F(13,10000)
print("accepted risk numerator upper",risk,"score floor",score)
