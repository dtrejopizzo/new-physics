from fractions import Fraction as F
from math import comb
def low(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k)),b**n)
def expminus(x):
    assert x>0
    a=t=F(1)
    for i in range(1,61):
        a*=x/i
        t+=a
    return 1/t
def shortage(mu,k):
    assert mu>k
    return expminus((mu-k)**2/(2*mu))
eta=F(95,100)
x=(1-eta)*(1-eta*F(9,10))
assert x==F(725,100000)
assert 2*F(1,5)**2 < F(39,40)**2*(1-F(956,1000)**2)
assert F(66,1000)*F(996,1000)>=F(65,1000)
assert F(1,2)+(F(237,10000)-F(1,2))/(1+4*x)+F(4,1000)<F(42,1000)
a=low(1900,103,F(65,1000))
b=1-low(1900,103,F(42,1000))+4*expminus(F(6))
b+=2*shortage(10000*eta**6/18,300)
b+=shortage(80000*4*eta**10*F(9,10)/81,1900)
print('Per million upper bounds',a*10**6//1+1,b*10**6//1+1)
assert max(a,b)<F(1,20)
