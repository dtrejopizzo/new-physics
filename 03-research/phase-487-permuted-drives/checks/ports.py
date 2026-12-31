from fractions import Fraction as F
from math import factorial
def low(x):
    return sum(x**i/factorial(i) for i in range(100))
def up(x):
    return sum(x**i/factorial(i) for i in range(25))+x**25/factorial(25)/(1-x/26)
assert F(99,100)**2/F(1014,1000)**2>F(95,100)
assert F(80*80,790000)/F(1014,1000)**2<F(8,1000)
P=F(940854,10**6)*F(99,100)**2/F(1014,1000)**2
print("release lower millionths before switching correction",int(P*10**6))
assert P>F(896,1000)
delta=F(8,1000)
assert F(996,1000)*(1-delta)/(1+delta/P)>F(978,1000)
assert F(1005,1000)+delta/P/F(9999,10000)<F(1015,1000)
assert F(2*250**2*18,10**14)<F(3,10**8)
assert F(6,10**8)/F(89,100)<F(1,10**7)
n=16000
l=F(978,1000)
h=F(1015,1000)
err=F(2,10**7)
e=F(55,100000)*l-err
mu=F(66,10)*h+n*err
unsafe=(1+(n-1)*e)/low((n-1)*e)+4*up(19-mu)*(mu/19)**19
U=F(1,10**6)
r=300*U
t=340*U
w=100*U
A2=F(1,2)/(F(3,100)-4*r/3)
q=F(96,100)*l
edge=n*(q*A2*((r**3-(t-w)**3)/(3*r*r)+t+w-r)-err)
flat=n*(q*A2*2*w-err)
def left(x):
    return (x/18)**18/low(x-18)
miss=12*left(edge)+2934*left(flat)
timing=2/low(n*(q*A2*(200*U)**3/(3*r*r)-err))
for risk in [F(92311,10**6),F(89048,10**6),F(85852,10**6)]:
    total=risk+unsafe+miss+timing+F(14,10**9)
    print(*(int(v*10**6)+1 for v in (unsafe,miss,timing,total)))
    assert total<F(1,10)
assert 6400*F(4,100)/F(1014,1000)**2<250
assert F(9988,10000)**2/F(10005,10000)**2*F(9999,10000)>F(996,1000)
assert F(10005,9988)**2/F(9999,10000)<F(1005,1000)
