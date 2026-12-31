from fractions import Fraction as F
lam=32
pi=F(22,7)
xi=power=F(49,50)
eta=F(1023,1024)
r=1-pi*pi/(2*lam*lam)
tau=power*eta**2*r*r
t=F(91,100)
A=(1-t*t)/(1+2*t+2*t*t)
e=(A+2-2*t)/4
assert tau>F('.96867')
assert 1-tau*(F(1,4)+xi*(F(3,4)-e))<F('.098')
assert (xi*tau*(1+t))**2*A>F('.355')**2
# Full-line power upper using k >= pi/(1+2/lambda).
upper=power*eta**2/(1+(F('3.14159')/(lam+2))**2)
assert upper-tau < F('.0012')
assert F(400,lam)==F('12.5')
print('delayed sine: tau > 0.96867; delta < 0.098; L > 0.355')
print('gap to full-line power ceiling < 0.0012; delay 12.5 ps at 400 ps')
