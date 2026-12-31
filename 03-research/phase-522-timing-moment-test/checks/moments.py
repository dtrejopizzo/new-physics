from fractions import Fraction as F
from math import isqrt
pi=F(22,7)
w=35*pi/39
T=F(2,25)
# 35*7/78=3+11/78, 35*15/78=7-21/78
assert 35*7==3*78+11 and 35*15==7*78-21
def coslow(x):
    return 1-x*x/2
C=1-w*w*(F(1,12)-1/(2*pi*pi))/2
bound=C*(2*coslow(11*pi/78+w*T/2)+coslow(21*pi/78))
delta=bound-F(3,2)-3*w*T/2
print('margin millionths',int(delta*10**6))
assert delta>0
a=F(8,30)*T**7
integral=F(2,7)*F(isqrt(a.numerator*10**40//a.denominator),10**20)
gap=integral/(16**3*F(16,15)*F(8,5))*F(2,1)/pi*delta**2/20
print('gap lower attounits',int(gap*10**18))
