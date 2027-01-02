from fractions import Fraction as F
from math import factorial
def exp_lower(x):
 return sum(F(x)**j/factorial(j) for j in range(100))
t=F('.014')
h=F('.0002')
s=F('.225')
delta=F('.15')
m=1-delta**2/8
leak=delta**2/8
assert 5*t==F('.07')
assert (F(3,8)/F('.46'))**2 < F('.93')**5
def gain(s):
 L=4*h+s*leak
 return (t*(F('.12')*F('.923')*s*m-L)-t*t*F('.325'))/2-F('.46')*t*t*(F('2.5')*F('1.002')*s+5*L+t*t*F('.325'))
assert gain(1)>gain(s)>0
x=70000*gain(s)
eps=580000/exp_lower(20)+F(1,10**8)
fail=70000*(F('.641')*h)**2+13/exp_lower(x)+eps
print('gain lower ppm',int(gain(s)*10**6),'replacement plus bath upper ppm',int(eps*10**6)+1,'miss upper ppm',int(fail*10**6)+1)
assert fail<F('.05')
