from fractions import Fraction as F
from itertools import product
# Exact polynomial identities sampled at rational coefficients.
a=F(1,8)
for k,l in [(F(-1,100),F(-1,200)),(F(-1,100),F(1,200))]:
    total=reward=posterior=info=mixed=F(0)
    for i,j,m,h in product((-1,1),repeat=4):
        u=1+k*i*j
        v=1+l*j*h
        p=u*v/16
        assert p>0
        first=a*i/u
        last=a*h/v
        score=first+last
        fixed=a*(i+h)
        total+=p
        reward+=p*(2*score*fixed-fixed**2)
        posterior+=p*(score-fixed)**2
        mixed+=p*first*last
        info+=p*score**2
    assert total==1 and mixed==0
    assert info==a*a*(1/(1-k*k)+1/(1-l*l))
    assert reward==2*a*a*(1-k*l)
    assert posterior==info-reward
    print('feedback product',k*l,'fixed reward shift',reward-2*a*a,'mixed information',mixed)
