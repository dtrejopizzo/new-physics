from fractions import Fraction as F
from math import factorial
delta=F(1,100000)
tail=3*(F('6.3')/50)**8
gap=F(9,10**6)
assert delta-tail>gap
assert sum(F(12**i,factorial(i)) for i in range(40))*gap>1
assert 15**2*(1-tail)**2>3*200/3
D=21000
assert D>15*(1350+4)
peak=2700
assert peak**3*gap>8*D
assert D**2<gap*(10**7)**2
assert 10**7+peak**3//2<10**10
assert 9*delta/(1-delta)<F('.000091')
assert F('.000091')+F('.000059')==F('.00015')
print('BT=200 angular; action < 36; peak < 2700; slew < 1e10')
print('packet TV < .000091; remaining post-herald allowance .000059')
