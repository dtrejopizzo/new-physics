from fractions import Fraction as F
from math import factorial
def low(x,n=24):
    return sum(x**j/F(factorial(j)) for j in range(n))
L=6
q=F(9,50)
e=F(1,20)
r=F(1,5000)
amp=(3*F(22,7)/4+e)/(2*q)
assert amp<7
assert (F(1,4)-e)**2>=4*amp**2*r/(1-r)
assert 4*F(3,2)*F(1,4)**6<F(1,500)
pulses=1250
t=2*F(4,5)*49*r
f=(1+1/low(t,6))/2
assert f**pulses<F(1,10000)
assert 3/low(F(41,10))+F(1,10000)<F(1,20)
print('audit slots',L*pulses,'incident mean probe quanta',L*pulses*49)
print('false port pass below 0.0001, joint below 0.05')
s=[1,-1]*3
assert sum(s)==0 and sum(x*x for x in s)==6
assert F(22,7)/(24*q)<1
assert sum((-L*q*q/2)**j/F(factorial(j)) for j in range(6))>F(904,1000)
print('common and alternating displacement sums',sum(s),sum(x*x for x in s))
