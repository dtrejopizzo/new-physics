from fractions import Fraction as F
from itertools import product
count=0
for i,j,t,b in product(range(1,10),range(1,10),range(1,10),range(-8,9)):
    re,im=F(i-5,5),F(b,10)
    p=1-re*re-im*im
    if p<=0: continue
    v1,v2=F(10+j,20),F(19,20)
    w=F(t,10)
    v=w*v1+(1-w)*v2
    X=w+3*(1-w)
    Y=w*v1+3*(1-w)*v2
    cov=Y-v*X
    d=2*(1-re)
    cost=d*Y-((1-re)**2+im**2)*v*X
    assert cost==p*v*X+d*cov and cost>=p*Y>=p*X/2
    for V in (v1,v2):
        z2=(V+(re-1)*v)**2+(im*v)**2
        assert V**2-z2==d*v*(V-v)+p*v*v
        if V>=v: assert z2<=V**2
    count+=1
print(count,'rational complex rotation and cost checks')
