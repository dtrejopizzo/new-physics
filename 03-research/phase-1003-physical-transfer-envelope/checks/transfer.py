from fractions import Fraction as F
# exp(1.4)>4, hence sqrt(log 4)<1.184
from math import factorial
assert sum(F(7,5)**j/factorial(j) for j in range(7))>4
assert F(1184,1000)**2>F(7,5)
pole=F(8,100000)
matrix=F(5,100000)
delta=F(1184,1000)*(pole+matrix*(1+pole))
clock=F(12,1000)
q=F(3,4)
eps=F(3,10000)
assert delta+q*clock**2<eps
temp=F(25,10000)
gap=F(311649,819200)-2*F(12,6)*q*4*temp-4*eps
assert gap>F(34,100) and 200*gap**2/2>11
d1=F(62,10)
d2=F(71,10)
assert F(36,100)*102/6<d1 and F(36,100)*702/36<d2
c1=2*d1+4
c2=2*d2+12*d1+24
assert 2+c1<19 and c1+c2<130
print("capture error upper",delta)
print("science cell error upper",delta+q*clock**2)
print("reference contrast lower",gap)
print("baseband amplitude and slew upper",2+c1,c1+c2)
