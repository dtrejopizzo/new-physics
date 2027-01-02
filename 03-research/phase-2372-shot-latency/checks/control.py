from fractions import Fraction as F
from math import comb, factorial
assert sum(F(12**j,factorial(j)) for j in range(40))>160000
def moment(j):
    return F(2**(j+1),j+1)+F((-1)**j*factorial(j),6**(j+1))+sum(F(comb(j,k)*2**(j-k)*factorial(k),6**(k+1)) for k in range(j+1))
def gram(j):
    return F(30*44,7*160000*4)*(moment(j+4)+moment(j+2)/2+moment(j)/16)
det=F(28,9)*(gram(0)*gram(2)-gram(1)**2)
print("vacancy upper",det)
assert det<F(7,1000000)
assert 2*F(135,1000)*100000*det<F(36,100)
a=F(2,5)
X=a**4/12-a**5/20
Y=a**5/20-a**6/30-X/2
gap=30*30/a**5*(28*Y**2-X**2)
assert gap>F(235,1000)
assert (4*F(22,7)/a)**2+22**2<2*33**2
assert 4*2*F(33,10000)<F(27,1000)
assert (gap-F(1,1000))/2-F(27,1000)>F(89,1000)
assert 2*4000*F(30,1000)**2>7
assert sum(F(7**j,factorial(j)) for j in range(20))>1000
print("cross",gap,"per hypothesis error below 1/1000")
