from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(int(x*10**24))+1,10**12)
def ceil(x):
    return -(-x.numerator//x.denominator)
N,n=100000,32826
assert 50760+3*n//2+1==N
a,r=F(2,1000),F(1,1000)
g,p=F(43,100),F(17,60)
assert (F(89,100)**2*F(96,100))**2>=3*g*g
eta=F(18,1000)
noise=up(4*(F(1,2)+eta)/(n*p*g*g))
for delta in (F(0),F(8,1000),F(10,1000),F(12,1000),F(15,1000)):
    bias=delta/2+up(F(3))*(a+r)
    err=eta+(F(1,2)+eta)*bias
    upper=F(1,48)+4*(noise+err)**2/(F(95,192))**2
    info=F(2,3)*((delta/2+a+r)**2+2*(a+r)**2)+2*r*r
    lower=1/(1+N*info)
    print('angle mrad',1000*delta,'tag upper ppm',ceil(upper*10**6),'signal lower ppm',int(lower*10**6),'relative reduction floor ppm',(1-upper/lower)*10**6//1)
