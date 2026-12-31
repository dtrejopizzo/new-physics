from fractions import Fraction as F
from math import factorial
c=F(21,25)
s2=1-c*c
k2=c*c*s2/2
m=(2*c*c-1+c)/2
assert s2*s2/64+s2/8<F(1,25)
assert k2*F('3.11')**2>1 and 1/m+F('3.11')<F('4.72')
assert F('.6')*(1/m**2+1/k2)<F('7.34')
assert F('.6')/k2+F('3.11')**2/20000<F('5.82')
assert 1/m**2+1/k2+F('4.72')**2/20000<F('12.25')
assert (4*F('.923')**2-2)**2<2
def test(t,v,b,limit):
    x=100000*t*t/(2*(F(v)+F(b)*t/3))
    assert sum(x**j/factorial(j) for j in range(36))>limit
test(F('.923')*F('.0305')-F('.000472'),'7.35','4.73',160)
test(F('.334')-F('.000311')-F('.305'),'5.82','6.22',1000)
assert F('.85')**2*(F('.5')-2*(F('.018')+F(1,6000)))>F('.334')
assert (F('3.5')/316+F('.000472'))**2/F('.305')**2+F('.001')<F('.0026')
print('false issue < 0.05; nominal abstention < 0.001; nominal risk < 0.0026')
