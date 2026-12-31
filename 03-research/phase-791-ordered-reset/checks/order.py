from fractions import Fraction as F
from math import isqrt
for j in range(33):
    for k in range(j,33):
        e,f=F(j,32),F(k,32)
        g=(f-e)/(1-e) if e<1 else F(0)
        assert 0<=g<=1 and (1-e)*(1-g)==1-f
for n in list(range(1,4000))+[10**5,10**8,10**12]:
    used=0
    for j in range(n.bit_length()):
        b=F(1,2**j)
        m=isqrt(n*2**j)//100
        used+=5*m
        assert (100*m)**2<=n/b<(100*(m+1))**2
    assert used<=n//5
    assert 2*(n//5)+used+n//3<=n
for j in range(1,51):
    a=F(1,2**j)
    assert 1-2*a+a*a==(1-a)**2
    assert (a**4)**2/(a*a)**2==a**4
print('561 degradation identities, 4002 pilot budgets, 50 crossover checks OK')
