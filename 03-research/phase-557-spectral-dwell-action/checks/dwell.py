from fractions import Fraction as F
k0,k1=F(31999,1000),F(32063,1000)
rho=F(1,1000)
assert max(abs(k-32)/(k+32) for k in (k0,k1))<rho
C=F(501,500)
assert C*C>(1+rho)**2*32/k0
amp=F(8,10**13)
duration=10**10
pi=F(22,7)
# sqrt(3/8) < 0.613
assert F(613,1000)**2>F(3,8)
bound=C*10**5*F(613,1000)*amp*(2*k1+pi+amp)/64
old_lower=132*amp*duration/(2*64)
assert bound<F(1,10**7) and old_lower>4*10**4*bound
assert 4*(bound+F(8,10**8))<F(720,10**9)
print('dwell action upper, rounded up in ppb',1+int(bound*10**9))
print('uniform action lower',old_lower)
print('window fraction',F(duration,2*10**14))
