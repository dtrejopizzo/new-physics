from fractions import Fraction as F
from math import factorial
def atan(d,n):
    return sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n))
lo,hi=F(314159,100000),F(314160,100000)
assert lo < 16*atan(5,8)-4*atan(239,9)
assert hi > 16*atan(5,9)-4*atan(239,8)
def cos(x,n):
    return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(n))
upper=F(54,100)*cos(lo/19,5)*cos(lo/7,5)
c=cos(hi/21,4)
d_upper=(hi/21)**2/(21*c)
lower=F(4,5)*F(899,1000)*cos(hi/7,4)*(3*c-d_upper)/4
assert upper<F(48,100)<lower
m=F(532,1000)
assert lower/cos(hi/7,4)>m
assert m*(1-F(8,100)**2/2)>F(53,100)
v=F(72,100)-m*m
sigma=F(15,100000)
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(41))
tail=4/exp_lower(F(1,1000)**2/(2*sigma**2))
def risk(n,variance,amp):
    return (variance/(n*amp**2), (4*n*variance+3*n*(n-1)*variance**2)/(n*amp)**4)
def short(n):
    V,U=risk(n,v,F(53,100))
    return V/2+3*U/2+F(n+2501,2)*sigma*V+sigma**2*sum(i*i for i in range(n+1,2501))/(2*(2500-n))+tail
V,U=risk(80,v,F(53,100))
anchor=V/2+3*U/2+300*sigma*V+(300*sigma)**2/2+tail
grid=set(range(300,100001,300))
pilots=set(grid)
total=0
for block in range(8):
    n=26 if block else 80
    pre=set(range(2500*block+1,2500*block+n+1))
    pilots.update(pre)
    total+=(2500-n)*(m-F(54,100)*short(n))-len((grid-pre)&set(range(2500*block+1,2500*block+2501)))*F(54,100)
for k in range(66,334):
    count=max(0,min(100000,300*(k+1)-1)-max(20001,300*k+1)+1)
    V,U=risk(k//2,F(72,100)**2-m**4,m**2)
    pair=V/2+3*U/2
    assert pair<1
    total+=count*(m-F(54,100)*(anchor+pair))
x=F(2*8500**2,121*100000)
assert exp_lower(x)>140000
assert F(1,140000//2)<F(38,10000)**2
final=total/100000-F(76,10000)-F(1,70000)
print('distinct pilot attempts',len(pilots),'lower millionths',final*10**6//1)
assert final>F(48,100)
from math import isqrt,comb
counts=[1]
upper=0
for k in range(4):
    aff=sum(isqrt(a*b*10**16)+1 for a,b in zip(counts,counts[1:]))*F(1,10**8*4**k)
    upper+=F(54,100)*comb(3,k)*F(72,100)**k*F(28,100)**(3-k)*aff
    counts=[sum(counts[max(0,i-3):i+1]) for i in range(len(counts)+3)]
print('three adaptive pilot upper millionths',-((-upper*10**6)//1))
assert upper<F(48,100)
