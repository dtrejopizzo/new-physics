from fractions import Fraction as F
from math import factorial,isqrt
H=F(3,5)
J=F(1324273973,1536000000)
e=sum(F(1,factorial(i)) for i in range(16))
def up(x):
 return F(isqrt(int(x*10**24))+1,10**12)
a=F(707,1000)
assert a*a<F(1,2)
drift=8*up(H)*F(1,4)/(a*(1+a))
residual=1+up(16*H)
correction=up(8*H)*F(48,100)
assert e**3*F(48,100)**4>1
K=up(16+(drift+residual)**2)+correction
assert K<8
print('constant',-(-K*10**6//1))
for k in (1000,10000,25000,40000,50000,100000,1000000):
 U=H+(up(H/e)+8*up(F(1,k)))**2
 print(k,-(-U*10**6//1),int((J-U)*10**6))
 if k==50000:assert U<J
