from fractions import Fraction as F
from math import factorial
k=10**12
a=95*k//100
omega=200000
lam=10*F(101,100)**2
assert (a+1)**2>a*a+omega**2
t=F(1,100)
ex=1+t+t*t/2/(1-t/3)
x=k*omega**2/F(a*a)
assert (a+1)*(ex-1)-k*t < -100
assert x<1 and 2**100>10**20
err=16*lam/omega+9*F(1,10**20)
ratio=((1-err)/(1+err))**2*F(9999,10000)
release=(1-err)**2*F(a,k)*(1-x)
assert ratio>F(996,1000) and 1/ratio<F(1013,1000)
assert release>F(8,9)
print("release and ratio lower millionths",int(10**6*release),int(10**6*ratio))
assert sum(F(10**j,factorial(j)) for j in range(25))>20000
assert 8*10*(100+10+F(1,2))<95**2
L=4*F(94,100)*(1-F(11,20000))-F(95,20000)
bound=L-12*F(1007,1000)*F(16,100)**2
assert 4*F(94,100)*F(1,100)*bound>F(1013,1000)-F(8,9)*F(996,1000)*F(9999,10000)
print("contrast lower millionths",int(10**6*bound))
