from fractions import Fraction as F
from math import comb
a=F(1,20)
R=1-a
for pattern,f in [('paired',1-R),('independent',1-R**2),('disjoint misses',2*(1-R))]:
    ratio=max(0,f/a-1)
    print(pattern,'eligible',f,'external per test',ratio)
    assert f/(1+ratio)<=a
    if ratio:
        assert f/(1+ratio-F(1,1000))>a
# Conditional size under either hidden sign, deterministic tie to sign one.
cases=0
for n in range(1,17):
    for i in range(n+1):
        k=min(i,n-i)
        z=0 if not k else a**k
        base=(a-z)/(1-z)
        assert 0<=base<=1 and z+(1-z)*base==a
        cases+=1
print('conditional size cases',cases)
N=100000
C=5
b=F(1,42)
def exp_bounds(x):
    assert 0<=x<1
    total=term=F(1)
    for j in range(1,7):
        term*=-x/j
        total+=term
    return total-term,total
Q=10**22
def power_bound(x,n,up):
    v=(x.numerator*Q+(x.denominator-1 if up else 0))//x.denominator
    y=Q
    while n:
        if n%2:y=(y*v+(Q-1 if up else 0))//Q
        n//=2
        v=(v*v+(Q-1 if up else 0))//Q
    return F(y,Q)
c=F(C,N)
u=R*exp_bounds(c)[1]+a*exp_bounds(b*c)[1]*(1+exp_bounds(2*(1-b)*c)[1])/2
tail=F(C*C,2*comb(N//2,2))
lo=1-(1-a)*power_bound(u,N,True)-tail
hi=1-(1-a)*power_bound(exp_bounds(c)[0],N,False)
print('ideal parity power millionths lower, oracle upper',int(lo*10**6),int(hi*10**6)+1)
assert lo>F(99359,100000) and lo<=hi
