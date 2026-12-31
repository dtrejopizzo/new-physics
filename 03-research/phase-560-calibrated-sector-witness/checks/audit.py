from fractions import Fraction as F
from math import factorial
pi=F(22,7)
d=256
# normalized fourth moment of the difference of two independent centers
m4=sum(2*(d-j)*j**4 for j in range(1,d))/F(d**6)
assert m4>F(66,1000)
var=F(1,12)+F(1,4*2048**2)
p=1/pi**2*(1-pi**2*var/3+F(314,100)**4*m4*(F(1,120)-pi**2/5040)-F(1,500))
assert 20*F(1,4096*8*6)<F(11,100000)
alt=p-F(11,100000)-F(2,10**6)
u=F(120,2048)*F(1005,1000)
assert u<F(243,1000)**2 and F(1,5000)<F(1415,100000)**2
null=(F(243,1000)+F(1415,100000))**2+F(8,10000)
t=F(3550,50000)
print('ppm null ceiling and alternative floor',int(null*10**6)+1,int(alt*10**6))
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(40))
for n in [10000,40000]:
    assert (1+8/(1-F(8,n)))/exp_lower(F(8))<F(5,1000)
for gap,top in [(t-null,t),(alt-t,alt)]:
    assert gap>0
    z=50000*gap**2/(2*top)
    print('rate',int(z*1000))
    assert 1/exp_lower(z)<F(4,1000)
assert 0<null<t<alt<F(8,100)
assert (40000**2*F(5,10**7)**2+10000**2*F(2,10**6)**2)/2<F(1,1000)
