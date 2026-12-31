from fractions import Fraction as F
from math import factorial
eta=w=F(49,50)
v=F(24,25)
def pm(k,p):
    return factorial(32)//factorial(k)//factorial(32-k)*p**k*(1-p)**(32-k)
p=(1+eta**2*w)/2
err=max(sum(pm(k,p) for k in range(24)),sum(pm(k,F(1,2)) for k in range(24,33)))
b=F(1,100)+err
assert b<F(14,1000)
assert 1+v*v>F(69,50)**2
win=F(1,2)+w*eta**2*F(69,50)/4
threshold=F(307,400)
bad=(1+2*b)**500/3**25
print('pilot error ceiling /1e6',-(-err*10**6//1))
print('bad blocks tail ceiling /1e6',-(-bad*10**6//1))
assert win*F(95,100)>threshold
for x in (threshold-F(3,4),win*F(95,100)-threshold):
    e=2*500*67*x*x
    print('tail exponent floor',e.numerator//e.denominator)
    assert e>16
assert F(27,10)**16>10**6
assert 500*200==100000 and 2*32+2*67+2==200
