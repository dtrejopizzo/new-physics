from fractions import Fraction as F
from math import factorial
def low(x,n=32):
    return sum(x**j/factorial(j) for j in range(n+1))
def high(x,n=32):
    return low(x,n)+x**(n+1)/factorial(n+1)/(1-x/(n+2))
assert high(F('5.125'))<198<low(F(6))
assert low(F(23))>10**9 and low(F('28.875'))>10**11
rho=F(1,10**9)
empty=F(1,10**11)
lo,hi=F('.009999'),F('.010001')
assert lo<1/(1+(198+empty+2*rho)/2)
assert hi>1/(1+198/(2+2*rho))
assert 1/(4+4*rho)>F('.2499')
assert (1+empty+2*rho)/2 < F('.50001')
r=F('.35')
d=F('.25')
assert F('.2499')+lo/2-hi*r>F('.5')-d
assert F('.50001')+hi/2+hi*r<F('.5')+d
lower=1/(2*100000*hi**2/(F('.25')-d*d)+1/r**2)
pi=F(22,7)
assert F('.001')**3/(8*pi)>empty
tau=F('.01')
assert empty+tau*(F('.001')**2+2*pi*tau*F('.001')+2*pi*pi*tau**2)<F('.0046')**2
pl,ph=lo/2,hi*(1+rho)/2
assert ph/2 < F('.0501')**2
bg=(F('.0046')+F('.0501'))**2
a,b=F('.945'),F('.955')
gain=F('.00475')
rel=max(b*ph/gain-1,1-a*pl/gain)
risk=b*(bg+ph/2)/(50000*gain**2)+rel**2*r**2
print('background',bg,'upper',risk,'lower',lower,'ratio',risk/lower)
assert risk < F('.0047') and risk/lower < F('.55')
assert F('3.14')**2/F('6.25')>F('1.5') and pi**2/F('6.25')<F('1.6')
assert high(F('3.2'))<25 and high(F('3.6'))<37 and high(F('.4'))<F('1.5')
assert 4*F('7.1')*(F('.5')+F('1.1')+F('5.1'))<191
assert 32/(2*F('3.14'))<F('5.1')
assert F('1.42')*191/(2*F('3.14'))<44
assert 8*37*8<2400
assert F('.21')**2<1-b
assert 3/F('.21')<15 and 2400/F('.21')+27/(2*F('.21')**3)<13000
