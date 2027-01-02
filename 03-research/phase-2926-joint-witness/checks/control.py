from fractions import Fraction as F
from math import factorial
t=F(11,1000)
h=F(2,10000)
s=F(225,1000)
assert 2*F('.923')**2-1 < F('1.414')/2
assert F('1.414')**2<2
assert 9 < 25*F('.945')**5
# 3/8 * .945^(-5/2) < .44
assert (F(3,8)/F('.44'))**2 < F('.945')**5
assert (F('.5004')/F('.5'))**2<F('1.002')
def gain(s):
 return (t*(F('.12')*F('.923')*s-4*h)-t*t*F('.325'))/2-F('.44')*t*t*(F('2.5')*F('1.002')*s+20*h+t*t*F('.325'))
assert gain(1)>gain(s)>0
x=70000*gain(s)
fail=70000*(F('.641')*h)**2+13/sum(x**j/factorial(j) for j in range(40))+F(1,10**8)
print('gain lower ppm',int(gain(s)*10**6),'miss upper ppm',int(fail*10**6)+1)
assert fail<F('.05')
