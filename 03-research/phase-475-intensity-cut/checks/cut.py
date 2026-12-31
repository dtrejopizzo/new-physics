from fractions import Fraction as F
L=F(3,100)
r=L/100
n=512
# Distance between plateau points = 2r + u + v
def kernel(j):
    s=F()
    for k in range(1,17):
        t=2*r+(L-2*r)*F(j+(2 if k%2 else 0),n)
        pi=F(22,7) if k%2 else F(314,100)
        s+=(-1)**(k+1)*5*k/(k*k+(10*pi*t)**2)
    return F((s*10**8)//1,10**8)
gap=2*(L-2*r)**2/L/n**2*sum(min(j+1,2*n-1-j)*kernel(j) for j in range(2*n-1))
print("gap lower millionths",int(10**6*gap))
assert gap>F(8,100)
# central binomial bound and geometric tail
z=F(66,10000)
m=50000
assert z*z<F(45,100)*F(9999,10000)/10000
from math import factorial
p=(1+z)/(2*z*316)/sum((m*z*z)**j/factorial(j) for j in range(10))
print("two-sign union upper millionths",int(2*p*10**6)+1)
assert 2*p<F(1,10)
