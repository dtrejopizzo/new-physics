from fractions import Fraction as F
from math import factorial
R=32
err=F(1,24*R**2)
surv=sum((-F(45,100))**j/factorial(j) for j in range(6))
assert surv>F(63,100)
# Norm gap for the unfiltered alarm and worst lower survival amplitude
a=F(988,1000)*F(32,100000)
assert F(14,1000)**2<F(63,100)*a
q=F(99,100)*(F(14,1000)-err)**2-F(3,10**7)
assert q>F(3,5)*a-F(3,10**7)
x=F(27,10**5)+F(102,10**6)
assert 58*(F(22,7)/2**22+F(1,10**6)+F(5,10**10*4096))<F(102,10**6)
loss=(x+err)**2+F(3,10**7)+F(1,100)**4
assert loss<F(5,10**7)
assert F(4,500)<F(1,100)
print('cycle discrepancy ceiling ppb',int(err*10**9)+1)
print('alarm floor ppm',int(q*10**6))
print('clean ceiling ppb',int(loss*10**9)+1)
print('intervals per shot',58*2*64*R)
