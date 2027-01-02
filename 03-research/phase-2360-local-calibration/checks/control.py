from fractions import Fraction as F
from math import comb,factorial
for den in (100,500):
    num=sum(comb(4000,i)*(den-1)**(4000-i) for i in range(15))
    if den==100:
        assert num*500000<den**4000
    else:
        assert num*1000>982*den**4000
d=F(999,1000)
l=F(175,136)
a,b=F(59,100),F(61,100)
s=F(99,100)
u=F(21,10000)
p=F(123,1000)
c=s*d**10*(d*d+a*a)/2-F(5,10000)
assert c>F(65,100)
assert (1-F(1,100000))*F(3,16)*c-F(5,100000)>p
assert 2*F(99,100000)/(s*d**10)<u
assert F(136,100)*d/(1+b*b+u)>F(9875,10000)
assert F(136,100)/(d*d+a*a-u)<F(10125,10000)
assert F(11,10)*F(69,100000)+F(15,10**6)/(F(65,100)*l)+F(12,100000)/(p*l)<F(155,100000)
k=1220
m=11300*p
assert (m-k)**2/(2*m)>10
t=F(42,100)
v=(F(100,288)+F(400,128))/(k*l*l)
bias=F(6,100)*(F(14,1000)+F(5,175))+F(5,2)*F(155,100000)
root=F(28626,10**6)
assert ((1-t*F(180,175))*F(4,100))**2+t*t*v<root**2
risk=((root+t*bias)**2+F(8,20000)*F(4,100)**2)/(1-F(12,100)**2)
assert risk<F(1,1000)
score=F(3,8)*(s*(F(85,100)*d**11*a-F(15,10**6))-F(5,24)*((1+b*b)/2+F(99,100000)))-F(24,100000)
assert score>F(12,100)
assert min(F(9645,100000)-F(7,96),F(12,100)-F(9645,100000))>F(235,10000)
x=F(90400,8)*F(235,10000)**2
assert sum(x**j/factorial(j) for j in range(25))>500
print("pilot checks passed; risk",risk,"score",score)
