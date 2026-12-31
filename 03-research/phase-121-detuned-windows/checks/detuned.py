"""Exact rational margins. One time unit is one ns, frequency in GHz."""
from fractions import Fraction as F
from math import factorial
def ex(x,n=36):
    return sum(x**j/factorial(j) for j in range(n))
def logs(n):
    return 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(n))
assert F(693,1000)<logs(6)<logs(6)+F(3,3**13)<F(694,1000)
# 1/pole time ratio = 4 log(2)
lo,hi=4*F(693,1000),4*F(694,1000)
action=34-60/lo
assert ex(action)>200000
assert hi/(2*F(314,100))<F(443,1000)
assert 8*hi<23
var=60*hi/(4*F(314,100)**2)
assert var<F(423,100)
temp=F(1380649*3*10**13,10*662607015*10**9)
t=F(626,100)
assert temp<t and ex(40/t)>550
tail=F(1,550)+var/(20*t*t)+var/(2*40**2)
assert tail<F(86,10000)
d=F(1,400)
diff=1-2*F(1,200000)-2*tail-2*d
read=F(996,1000)
eta=F(99,100)
b=diff*(1-F(8,100)**2/4)*eta*read**2
g=F(95,100)*(eta*(1-F(18,100)**2/2)-(1-eta))*read**3
print("tail upper ppm",int(tail*10**6)+1,"contrast lower ppm",int(b*10**6),"gain lower ppm",int(g*10**6))
assert b>F(94,100) and g>F(9,10)
