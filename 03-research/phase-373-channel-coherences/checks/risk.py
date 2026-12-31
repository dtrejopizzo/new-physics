from fractions import Fraction as F
from math import factorial
def lower(x,n):
    return sum(x**j/factorial(j) for j in range(n+1))
def upper(x,n):
    return lower(x,n)+x**(n+1)/factorial(n+1)/(1-x/(n+2))
assert upper(F('.64'),10)*3/94 < F('.061')
assert lower(F('11.68'),16)>100000
assert lower(F(3),8)<F(94,3) and upper(F(3),10)<F(94,3)
assert lower(F(4),7)>F(94,3)
assert lower(F(36),30)>10**10
rho=F(1,10**10)
lo,hi=F('.05999'),F('.06001')
assert lo < 1/(1+(F(94,3)+F('.00001')+2*rho)/(2))
assert hi > 1/(1+F(94,3)/(2+2*rho))
m=F('.469')
assert (1-F('.061'))/(2+2*rho)>m
assert (1+F('.00001')+2*rho)/2 < F('.50001')
eta=F('.995')
v=F('.061')+F('.00001')+3*rho+hi/2-lo*m+(1-eta)
r=F('.35')
risk=v/(50000*(eta*lo)**2)
d=F('.052')
assert m+lo/2-hi*r>F('.5')-d
assert F('.50001')+hi/2+hi*r<F('.5')+d
bound=2/(2*100000*hi**2/(F('.25')-d*d)+20/r**2)
print('variance',v,'risk upper',risk,'risk lower',bound,'ratio',risk/bound)
assert risk/bound < F('.60')
assert upper(F('.64'),10)<2
assert hi*(1+32+(32**2*2+1+2)/2)<70
assert 2*F('.00002')*(1+F('.25')*9)**2<F('.00043')
spread=F('.0001')
gain=eta*F('.06')
rel=max((eta+spread)*hi/gain-1,1-(eta-spread)*lo/gain)
robust=(v+2*F('.00043')+spread)/(50000*gain**2)+rel**2*r**2
print('robust upper',robust,'ratio',robust/bound)
assert robust/bound < F('.60')
