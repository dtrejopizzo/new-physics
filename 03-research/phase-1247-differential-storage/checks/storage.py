from fractions import Fraction as F
from math import factorial
N=100000
a=F(28,10**14)
r=41422
age=sum(F(r-i) if i<r else F(i-r,2) for i in range(1,N+1))/N
err=8*317/sum(F(35)**j/factorial(j) for j in range(90))
correction=N*64*(2*a)**2
upper=F(17594339,10**12)+a*age+err+correction
assert upper<F(176,10**7)
print('Mean weighted age',age,'upper risk trillionths',int(upper*10**12)+1)
for t in [F(i,100) for i in range(100)]:
    w=1-t*(1-t)
    # direct construction: centered Bernoulli plus independent symmetric step
    dist={}
    for i,p in [(0,1-t),(1,t)]:
        for j,q in [(-1,w/2),(0,1-w),(1,w/2)]:
            dist[i+j]=dist.get(i+j,0)+p*q
    assert sum(dist.values())==1
    assert sum((k-t)*p for k,p in dist.items())==0
    assert sum((k-t)**2*p for k,p in dist.items())==1
print('100 fractional means checked')
