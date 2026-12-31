from fractions import Fraction as F
from math import factorial, comb
pi=F(22,7)
norm2=F(comb(16,8),2**16)
assert 9*norm2>1
assert 3*36*2*pi<680 and F('1.42')*680<970
assert 2*F('1.42')*3<9
thermal=F(1,4)**16+1/sum(F('12.8')**k/factorial(k) for k in range(32))
assert thermal<F('.0017')**2
u=F('.01')
assert u**2/(2*(1-u)**2)<F('.00715')**2
b=(F('.0017')+F('.00715'))**2
assert b<F('.00008')
d=F('.016')
r=F('.35')
assert 2*F('.00715')+F('.00715')**2+u*(F('.5')+r)<F('.023')
# real pulse and step sea give exactly half occupancy for the central signal
assert u*r<d
lower=1/(2*100000*u*u/(F('.25')-d*d)+1/r**2)
assert F('.01582')**2>F(1,4000) and F('.00226')**2>F(1,196000)
error=2*F('.01582')/F('.8')+F('.00226')
variance=(F('.0002')+F('.955')*(b+u/4))/(49000*(F('.9')*u/2)**2)
risk=variance+r*r*(error/F('.9'))**2
print('thermal upper',thermal,'bath',b,'risk',risk,'lower',lower,'ratio',risk/lower)
assert risk < F('.003') and risk/lower<F('.27')
for peak,slope,den in [(F('4.26'),970,F('.99')),(3,680,F('.44')),(3,680,F('.21'))]:
    assert peak/den < 15
    assert slope/den+peak**3/(2*den**3)<5000
