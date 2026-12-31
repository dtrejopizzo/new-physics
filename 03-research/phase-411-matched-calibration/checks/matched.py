from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
pi=F(22,7)
n=3
c=F(2,5)
b2=F(1,2*n)
cols=[]
for l in range(n):
    L=2*(n-l)-1
    col=0
    for k in range(n-l):
        d2=(1-l*b2)*(b2 if k else 1-l*b2)
        sinc=1-(pi*k/L)**2/6
        assert sinc>0
        col+=(2 if k else 1)*(1+l*b2*b2/d2)/(d2*sinc**2*c**2)
    cols.append(col)
S=max(cols)
err=8*n*(pi**2/32)**9+pi*n*F(1,27000)
beta=2*err*up(n*S)
mu=F(4,5)*(1-beta)
assert mu>F('.7')
print('column square ceiling',-(-S//1),'beta ppm',-(-beta*10**6//1))
for batches,price,scale in [(50000,2,F(2)),(8333,12,F(4,3))]:
    var=scale*(c+2*err)*S
    risk=(2+var*batches/mu**2)/(batches+1)**2
    assert price*batches<=100000
    print('shots',price*batches,'risk upper millionths',-(-risk*10**6//1))
for budget,price,scale in [(50000,2,F(2)),(8333,12,F(4,3))]:
    weights=[(1-mu)**i for i in reversed(range(8))]
    sizes=[1+int((budget-8)*w/sum(weights)) for w in weights]
    sizes[-1]+=budget-sum(sizes)
    risk=F(2,3)
    for B in sizes:
        risk=risk*(1-mu)**2+scale*(c+2*err)*S/B
    assert price*sum(sizes)<=100000 and min(sizes)>0
    print('eight rounds',sizes,'risk upper millionths',-(-risk*10**6//1))
