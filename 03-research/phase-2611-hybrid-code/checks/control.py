from fractions import Fraction as F
from itertools import product
p=l=F(3,4)
for t in (F(0),F(1,8)):
    early=p/(1-t*t)
    late=l/(1-l*t*t)
    a=(1+l)/2
    code=a*(p*l/(a*a-t*t*l)+(1-p)*l*l/(a*a-t*t*l*l))
    hybrid=(early+code)/2
    assert hybrid>max(early,late)
    print(t,early,late,hybrid,hybrid/max(early,late)-1)
for t,x,v in product((F(0),F(1,8),F(2,5)),(F(0),F(1,2),F(4,5)),(F(1,2),F(4,5))):
    f=sum((i*x+j*v)**2/(4*(1+i*j*x*v+t*(i*x+j*v))) for i,j in product((-1,1),repeat=2))
    assert f<=x*x/(1-t*t)+(1-x*x)*v*v/(1-t*t*v*v)
print('18 parallel filter comparisons')
