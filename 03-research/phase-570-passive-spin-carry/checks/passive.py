from math import comb, factorial
from fractions import Fraction as F
for n in range(1,7):
    mult=[comb(n,k)-(comb(n,k-1) if k else 0) for k in range(n//2+1)]
    assert sum((n-2*k+1)*a for k,a in enumerate(mult))==2**n
    assert max(mult)<8 if n<6 else mult==[1,5,9,5]
    print(n,mult)
s=sum((-F(45,100))**j/factorial(j) for j in range(6))
assert s>F(63,100)
eps=F(1,20000)
a=F(988,1000)*F(32,100000)
assert F(14,1000)**2<s*a
assert F(99,100)*(F(14,1000)-eps)**2>F(3,5)*a
loss=(F(372,10**6)+eps)**2+F(3,10**7)+F(1,100)**4
assert loss<F(5,10**7)
print('clean ceiling ppb',1+int(loss*10**9))
