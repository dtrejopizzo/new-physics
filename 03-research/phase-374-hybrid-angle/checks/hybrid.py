from fractions import Fraction as F
from math import factorial
def low(x,n):
    return sum(x**j/factorial(j) for j in range(n+1))
def high(x,n):
    return low(x,n)+x**(n+1)/factorial(n+1)/(1-x/(n+2))
assert high(F(4),12)<55 and high(F('.32'),10)<F('1.4') and high(F('.64'),10)<98*F('.0194')
assert low(F('11.68'),16)>100000 and low(F(36),30)>10**10
rho=F(1,10**10)
lo,hi=F('.01999'),F('.02001')
assert lo<1/(1+(98+F('.00001')+2*rho)/2)
assert hi>1/(1+98/(2+2*rho))
m=F('.4902')
assert (1-F('.0194'))/(2+2*rho)>m
assert hi*(1+99+(98**2*2+1+2)/2)<225
assert hi<F('.142')**2 and 2*F('.00002')*(1+F('.142')*15)**2<F('.0004')
eta=F('.995')
v=F('.0194')+F('.00001')+3*rho+hi/2-lo*m+F('.0051')+F('.0008')
r=F('.35')
gain=eta*F('.02')
rel=max(F('.9951')*hi/gain-1,1-F('.9949')*lo/gain)
risk=v/(50000*gain**2)+rel**2*r**2
d=F('.018')
assert m+lo/2-hi*r>F('.5')-d
assert F('.50001')+hi/2+hi*r<F('.5')+d
lower=1/(2*100000*hi**2/(F('.25')-d*d)+1/r**2)
print('risk upper',risk,'hybrid lower',lower,'ratio',risk/lower)
assert risk/lower<F('.44')
assert F('3.14')**2/F('.64')>F('15.4')
assert F('1.4')*4*(low(F('15.4'),30)-1)/40>600000
