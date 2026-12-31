from fractions import Fraction as F
from math import comb
def upper(t,v,M):
    x=100000*t*t/(2*(v+M*t/3))
    term=s=F(1)
    for j in range(1,161):
        term*=x/j
        s+=term
    return 1/s
def ceilunits(a,k):
    return -((-a*10**k)//1)
h=F(78,100)
t=F(27,100)
assert t*t < (h*F(2,5))**2*F(3,4)
bad=2*upper(t,858,50)+4*upper(t,F(2145,5),50)
miss=upper(F(1,5),572,51)
b=sum(comb(17,j)*7**(17-j) for j in range(9,18))/F(8**17)
thermal=upper(h-b/2,572,51)
risk=miss+F(1144,100000)/h**2
print('upper millionths bad, miss, risk',*(ceilunits(x,6) for x in (bad,miss,risk)))
print('thermal upper units of 1e-21',ceilunits(thermal,21))
assert bad<F(4,100) and miss<F(32,1000) and risk<F(51,1000) and thermal<F(1,10**21)
