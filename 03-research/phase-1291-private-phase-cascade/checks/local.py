from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
b=2*F(1,50)**5*sum(abs(d)**5 for d in range(-6,6))+F(12,10000)
assert b<F(131,100000)
g=F(96,100)
assert F(999,1000)*(1-F(12,100)**2/2)**5>g
assert g*g*3/4>(F(695,1000)+4*b+F(13,100))**2
assert F(695,2000)>F(334,1000)+10*b
t=tail(79000*F(13,100)**2/200)
assert 4*t<F(6,1000)
miss=8*tail(5000*(g/2-4*b)**2/128)+t+8*tail(79000*F(15,100)**2*F(85,100)/200)
assert miss<F(1,100)
print('alias bound',b,'coverage > .994, conditional power > .99, pulses',99000*5)
