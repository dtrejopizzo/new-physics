from fractions import Fraction as F
from math import factorial
p=F(22,7)
e=F(1602176634,10**28)
unit=e*10**15
hbar=F(662607015,10**42)*10**12/(2*p*e)
H=F(662607015,10**42)*10**12/e
mu=12*F('.541')
ell=153
price=F('.1')
target=6*F('.97')*ell*F('.00049')
assert target>270*unit/price
assert price*12*ell>183
base=(24*64+2*27500*64/F(63))/100000
D=(10*unit/(30*hbar))**2*(mu+mu**2/4+mu*F("2.55")/2)
s=1-D/2
assert s>0
print('s above ppm',s*10**6//1,'ratio below ppm',base/(s*s)*10**6//1+1)
assert base<s*s
C=F('.30')
duration=H*C/unit
assert 7<duration<8
assert unit/C<F('.000535') and p*unit/C/duration<F('.00022')
assert C/(12*ell)<F('.000164')
def ex(x):
    return sum(x**j/factorial(j) for j in range(41))
r=1/ex(24*F('.540'))
assert r<F('.000003')
g=F('.997')**2*F('.98')**2*F('.707')
n,m=27500,22500
high=(F(2,n)+F(2,m))/(3*g/4)**2+4/ex(m*g*g/64)
low=1-100000*r*r
print('unloaded duration fs below',duration*1000//1+1,'risk above ppb',low*10**9//1,'joint below ppb',high*10**9//1+1,'ratio above',low//high)
assert low>1500*high
assert mu<F("2.55")**2
assert low>1585*high
assert F(2*3139,1000)*F('2.38e-11')/F('3e-7')>F('.00049')
assert s>F('.916634') and base<F('.683263')*s*s
