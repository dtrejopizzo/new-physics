from fractions import Fraction as Q
from math import isqrt
d=16384
S=Q(d,2)
D=d-1-2*14*12
R=6*d
P=131071
assert R<P and all(P%j for j in range(2,isqrt(P)+1))
assert Q(28,9*3**24)<Q(1,10**10)
assert Q(4,5)**100< Q(1,10**8) and R>=100
assert Q(15,10**8)**2>=Q(2,10**14)
assert 128*Q(16,10**8)<Q(3,10**5)
p=Q(4999,10000)
t=Q(1,5)
assert S/(D*p)<Q(103,100)
for b,var in [(Q(1),(p-Q(3,50))**2),(Q(47,50),0)]:
    coef=t/b-Q(11,10)*t*t/b**2
    assert coef>0
    reward=p*(1-t*p)/b-11*Q(103,100)**2/(S*b*b)+coef*S*(p*p+var)/(S+1)
    assert reward>Q(516,1000)
    print('scaled reward lower',reward)
gain=Q(516,1000)/S-Q(1,D)
assert gain>Q(6,10**7)
print('modes',R,'label cap',P*P+R+1,'prior packets',D,'gain bound',gain)
