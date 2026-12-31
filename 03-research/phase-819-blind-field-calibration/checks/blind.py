from fractions import Fraction as F
from math import factorial
def upper(x):
    assert abs(x)<=1
    return sum(x**i/F(factorial(i)) for i in range(13))+3*abs(x)**13/factorial(13)
def lower(x):
    assert x>=0
    return sum(x**i/F(factorial(i)) for i in range(22))
N=6250
a=F(1,20)
x,y,z=F(929,10000),-F(1083,10000),-F(1084,10000)
assert upper(x)<=1+2*a-F(255,100000)
assert upper(y)<=1-2*a-F(255,100000)
assert 2*(upper(a)-1-a)<=F(255,100000)
assert upper(z)+2*(upper(a)-1)<=1
assert 2/lower(F(4))<F(37,1000)
mu=F(49,400)
v=F(1,4)
failure=F(0)
for i,j,k,t in [(x,y,-a*F(3,50),F(6,5)),(z,z,a*F(33,100),F(4,5))]:
    mgf=((v+mu)*upper(-t*i)/2+(v-mu)*upper(-t*j)/2+1-v+2*upper(-t*k))/3
    penalty=4*t+N*(mgf-1)
    print('exponent below',penalty.numerator*100//penalty.denominator+1,'hundredths')
    failure+=1/lower(-penalty)
failure+=1/lower(2*(F(2*N,3)-4000)**2/N)
assert failure<F(9,100)
G=F(21,5)
lo=2*G*F(3,50)
hi=2*G/8
factor=max(max(abs(1-r),F(1,3))+r/24 for r in (lo,hi))
bias=factor*F(5,31)+hi*9/(8*4096)
risk=bias*bias+2*G*G*F(33,100)/4000
assert risk<F(1,100)
print('conditional risk bound',risk)
print('false certificate below 0.037, example acceptance above 0.91')
