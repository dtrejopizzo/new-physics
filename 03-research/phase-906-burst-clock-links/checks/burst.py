from fractions import Fraction as F
from math import factorial
B=4
times=(1,B+1,2*B+1)
for start in range(1,2*B+2):
    assert sum(start<=x<start+B for x in times)<=1
for k in range(13):
    a,b=k//2,k-k//2
    assert a+b==k and max(abs(a-3),abs(b-3))<=3
assert (1+F(1,19))/2==F(10,19)
n=1800
assert sum(F(9**k,factorial(k)) for k in range(22))>8000
assert F(613,1000)**2>F(3,8) and 42**2<n
deficit=F(2,8000)+8*(1/(2*n*F(33,100)**2)+2*F(613,1000)/(F(23,100)**3*n*42))
base=F(97,100)*F(999,1000)*(1-deficit-F(1,1000))*F(4,5)*F(899,1000)*F(3,4)
cost=F(2608000000,10**6)*18*F(22,7)**2/8193**2
score=base-cost-F(2*11*16052076,10**11)
print('charged loss upper',cost,'score lower',score)
assert score>F(49,100)
