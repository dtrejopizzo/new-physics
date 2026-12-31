from fractions import Fraction as F
pi=F(22,7)
w=F(1,2**23)
delta=F(1,4096)
rate=w/delta
assert rate==F(1,2048) and rate<F(1,45)**2
assert 25000<2*F(314,100)/delta
assert 158**2<25000<159**2
alpha=F(2,10**8)
uniform=F(501,500)*159*F(613,1000)*alpha*(2*F(32063,1000)+pi+alpha)/64
assert uniform/45<F(1,10**7)
assert 158*F(6,10)*alpha>F(1,10**7)
K=601000000
# Bound on energy derivative of either local wave or momentum divided by 33
J=F(1001,1000)
deriv=J*(J*K+1+2*J*K)+3*2
moment=deriv+3*pi/w
assert moment<2*10**9
print('one period fraction',rate)
print('pulse bound rounded up ppb',1+int(uniform*10**9/45))
print('late window norm factor',F(2*10**9,10**13))
