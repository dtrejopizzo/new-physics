from fractions import Fraction as F
from math import factorial
def exp_low(x):
    return sum(x**j/factorial(j) for j in range(120))
n=16000
A2=F(1,2)/(F(3,100)-F(4,10000))
A=F(4111,1000)
assert A*A>A2
r=F(3,10000)
t=F(225,10**6)
w=F(120,10**6)
s=F(50,10**6)
assert t+591*s==F(3,100)-t and t+4*s-w>=r
mu=n*2*w*15000**2*(w*w/3+s*s/4)
assert mu<5
# sharper upper bound on exp(11) via exp(1)<2.72
bad=1/exp_low(F(64,10))+F(16,5)**(-16)*F(272,100)**11
edge=n*A2*((r**3-(t-w)**3)/(3*r*r)+t+w-r)
flat=n*A2*2*w
def left(x):
    return (x/15)**15/exp_low(x-15)
miss=16*left(edge)+1184*left(flat)
D=A*F(6,100)-F(9996,10000)/A
err=F(7,2)*F(49,100)*(D+2*A*r+8*A*t)+F(51,10000)+F(1,100)
assert err<F(4,100)
assert F(67,100)-11*D-2*A*1720*t*t-F(1,9999)>F(63,100)
z=F(63,10000)
m=42000
risk=(1+z)/(z*354)/exp_low(m*z*z)
assert bad+risk<F(1,10) and miss+risk<F(1,10)
for val in [bad,miss,err,risk,bad+risk,miss+risk]:
 print(int(val*10**6)+1)
