from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
k=F(29,100)
assert (1-2*k)**2>2*k*k and 2*k<1
gamma=F(16,15)
L=256
m=50000
for R in range(6,15):
    count=sum((3 if i==1 else 2)*(1+2*(R//i)) for i in range(1,R+1))
    variance=3*gamma*count/(2*k*k*m)
    bound=root(variance+F(4,(R+1)**2)+F(8,L**2))+F(1,(R+1)**2)
    print(R,count,int(bound*10**6)+1)
    if R==10:
        assert bound<F(35,100)
