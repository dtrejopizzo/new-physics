from fractions import Fraction as F
from math import factorial
n=304
lam=F('.8')
assert sum(F('1.61')**j/factorial(j) for j in range(14))>5
assert 2*n*F('1.61')<980 and 2*n*lam<980
assert F('.0128')**2>F('.9')*F('.055')/n
assert F('.023')**2>(2*F('.01582')/lam)**2/16+(3*F('.0275')/4)**2
d=F('.0002')
r=F('.35')
v=F('.25')+d/2+2*d*lam**2*r**2
up=v/(n*(F('.90')*lam)**2)+r*r*((F('.023')+F('.0128'))/F('.90'))**2
q=F('.90')*F('.0025')
low=q*(1-q)/(49000*(F('.955')*F('.005'))**2)
assert up < F('.0018') < F('.002') < low
print('summed variance',v,'pooled upper',up,'weak lower',low)
