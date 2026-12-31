from fractions import Fraction as F
from math import factorial
n=50000
p=F(325,10000)+F(17,9000)
d=F(45,1000)
z=F(13,10)
eps=F(5,1000)
angle=F(1,5)
beta=F(1,5)
loss=angle**2/4+angle**2/(16*beta)
e=F(99,100)
assert 2*7071**2<10000**2<2*7072**2
pos=e**2*F(92,100)*F(7071,10000)*(1-loss)
neg=e**2*F(7072,10000)*beta
mu=(1-2*d)*pos-d*neg-2*eps
null=F(1,2)+eps
threshold=F(528,1000)
assert null<threshold<mu
def tail(x):
 y=n*x*x/2
 return 1/sum(y**i/factorial(i) for i in range(100))
assert (n*d).denominator==1
bad=2*(1+p*(z-1))**n/z**int(n*d)
print('positive negative mean ppm',int(pos*10**6),1+int(neg*10**6),int(mu*10**6))
print('false miss ceilings per billion',*[1+int(x*10**9) for x in [tail(threshold-null),tail(mu-threshold)+bad]])
