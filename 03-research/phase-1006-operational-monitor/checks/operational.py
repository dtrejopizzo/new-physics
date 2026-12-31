from fractions import Fraction as F
from math import factorial
n=512
sigma=F(5,10000)
v=sigma**2/n
d=74
x=12
b=F(35,100000)
assert b*b/v>d+2*30+2*x and d*x<30**2
a=F(11,100000)
assert a*a>2*x*v
assert sum(F(x**j,factorial(j)) for j in range(35))>160000
delta=F(12,10000)
assert (2*b+F(1,100000))**2+F(1,25)/(64*720)<delta**2
C=F(6,5)
assert F(1184,1000)+delta<C and 2*C+C*(C*C+1)<6
s=F(12,1000)
err=2*a+F(1,100000)+4*delta*s+7*delta**2+F(3,4)*s*s
print("science excess error upper",err)
assert err<F(41,100000)
assert F(311649,819200)-F(3,100)-4*delta>F(34,100)
N=100000-4*n-800
k=F(36,100)
tau=F(57,1000)
assert N*(F(64,1000)-tau-k*err)**2/(2*k*k)>16
assert (1+k*k)/N<F(35,10000)**2
risk=(F(35,10000)+err)/tau+F(1,2**16)+F(2,2**11)
assert risk+F(12,160000)<F(7,100)
assert 100*4*d*n<15360000
print("monitor scalar readings at most",4*d*n,"science trials",N)
print("safe risk upper",risk,"near-nominal risk with zero fallback below 7/100")
