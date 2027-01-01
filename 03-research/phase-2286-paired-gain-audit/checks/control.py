from fractions import Fraction as F
from math import factorial
for a in [F(1,4),F(1,2),F(3,4)]:
    for j in range(101):
        s=F(j,400)
        t=F(1,8)
        u=t/(1+s/6)
        assert sum((1+s*k)*(1+F(k,6))*u for k in (-1,1))/2==t
        assert (t-u)/(1+t*t)>=s/100
        for k in (-1,1):
            c2=F(9,16)*(1+F(k,6))**2*(1+t*t)/(1+u*u)
            assert F(1,4)<=c2<=1
        b=F(1,64)
        probs={(i,k):((1+i*a)*(1+k*a)+i*k*b)/4 for i in (-1,1) for k in (-1,1)}
        assert min(probs.values())>=F(1,256) and sum(probs.values())==1
        assert sum(p*(i-a)*(k-a) for (i,k),p in probs.items())==b
x=20000*(5*F(5,32)/16)**2/9
assert sum(x**k/factorial(k) for k in range(12))>100
assert 100000-4*20000==20000
print('303 visibility and separation checks, paired moments, finite tail <1/100, 20000 signal slots')
