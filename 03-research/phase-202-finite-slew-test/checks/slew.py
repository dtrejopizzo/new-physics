from fractions import Fraction as F
pi=F(22,7)
a=F(17,10)
norm=1-F(2,36)
assert 2*pi/a<4 and 4*pi*pi/a<24
assert F(8,3)+4/norm**2<8
assert 10**2+((10+pi*2/8)/norm)**2<16**2
assert 10*16+F(29**3,2)<13000
p=F(13,400)+F(17,9000)
n=10000
bad=2*((1+p)**100/64)**100
l=F(45,1000)
mean=F(707,1000)*F(99,100)**2*F(88,100)
gap=mean-F(55,100)-F(1,100)/(1-2*l)
assert gap>l
x=n*l*l/2
total=t=F(1)
for i in range(1,60):
    t*=x/i
    total+=t
print('defect upper billionths',-(-bad*10**9//1))
from math import isqrt
def root_up(x):
    return F(isqrt(x*10**32//1)+1,10**16)
miss=(root_up(bad)+root_up(1/total))**2
print('coherent miss upper billionths',-(-miss*10**9//1))
assert miss<F(41,10**6)
