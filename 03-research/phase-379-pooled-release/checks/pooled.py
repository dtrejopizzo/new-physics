from math import factorial
from fractions import Fraction as F
n=612
lam=F('.8')
assert 2*n*lam<=98000*F('.01')
assert F('.0091')**2>F('.9')*F('.055')/n
assert F('.023')**2>(2*F('.01582')/lam)**2/16+(3*F('.0275')/4)**2
up=F(1,2)/(n*(F('.90')*lam)**2)+F('.35')**2*((F('.023')+F('.0091'))/F('.90'))**2
q=F('.90')*F('.0025')
low=q*(1-q)/(49000*(F('.955')*F('.005'))**2)
assert up<F('.0018')<F('.002')<low
assert 2*n*F(3,2)>98000*F(1,99)
assert sum(F(3,2)**j/factorial(j) for j in range(10))+F(3,2)**10/factorial(10)*2<5
print('pooled upper',up,'weak lower',low)
