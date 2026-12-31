from fractions import Fraction as F
from math import factorial, comb
def upper(x):
    assert x>0
    return 1/sum(x**i/factorial(i) for i in range(60))
assert 2**32<9*comb(32,16)
assert upper(F(148,16))<F(1,10000)
assert 1200*F(22,7)*(16+3008)+1200**3//2<900000000
d=F(16,10000)
x=(F(768,1000)-2*d)**2/2
wrong=15*upper(2000*x/(1+x))
pilot=F(736,1000)-F(69,100)-4*d
test=F(736,9000)-F(605,10000)-4*d/3
null=F(605,10000)-F(7,135)
assert min(pilot,test,null)>0
miss=wrong+upper(60000*pilot**2/16)+upper(140000*test**2/F(4,3)**2)
false=upper(140000*null**2/F(4,3)**2)
for name,p in [('false positive',false),('false negative',miss)]:
    assert p<F(1,100)
    print(name,'ppm <=',-(-p.numerator*10**6//p.denominator))
