from fractions import Fraction as F
from math import factorial
def exp_low(x):
    return sum(x**j/factorial(j) for j in range(30))
A2=F(1,1)/F(592,10000)
b=F(1,10000)
L=F(3,100)
r=F(986,1014)**2
M=A2/(1-b)
assert 15*r*(1-L*M)>F(69,10)
assert 15*M*F(301,10000)<F(77,10)
e=F(86,100000)
contrast=F(8,10)*r/F(1061,1000)*(1-F(4,10)**2/2-2*e-e*e)*F(293,10000)*F(96,100)*A2*(1-b)
assert contrast>F(30,100)
assert F(8,10)*F(8,9)>F(71,100)
for radius,error,amp in [(10,20,30),(8,35,71)]:
    x=F(radius,100)
    assert (x-x**3/6)**2>2*(F(error,1000)/F(amp,100))**2
A=F(4111,1000)
shape=F(7,2)*F(49,100)*(2*L*A-1/A+2*A*F(3,10000))
phase=7*L/2*F(18,100)
# midpoint error from uniform derivative bound, plus tail
slope=F(6,100)*(F(1,20)+4*F(22,7)*F(6,100)/2)
quad=slope*60*F(1,1000)/4+F(1,2)/exp_low(F(12))
assert shape+phase+quad+F(1,1000)<F(4,100)
risk=4/exp_low(29800*F(2,100)**2/2)+4/exp_low(9800*F(35,1000)**2/2)
total=risk+F(3829+1246+946+167,10**6)+F(14,10**9)
for v in (contrast,shape,phase,quad,risk,total):
    print(int(v*10**6))
assert total<F(3,100)
