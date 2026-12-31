"""Public sign margins from the DTW3 tail bound."""
from fractions import Fraction as F
L=1-F(2,200000)-2*F(8527,10**6)-F(2,400)
q=F(21,100)
assert 1-L**2<q**2
x=F(8,100)
b=(L*(1-x*x/4)-q*x/2)*F(99,100)*F(996,1000)**2
d2=1-L**2*(1-x*x/4)
risk=4/(100000*d2/(1-d2/72)+288*10)
print("imbalance lower",L,"branch lower",b,"gain squared upper",d2,"discard risk lower",risk)
assert b>F(95,100) and risk>F(530,10**6)
