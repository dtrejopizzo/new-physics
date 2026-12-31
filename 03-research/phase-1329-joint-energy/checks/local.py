from fractions import Fraction as F
for i in range(1,51):
    t=F(i,50)
    a=(1-t*t)/(1+t*t)
    b=2*t/(1+t*t)
    for j in range(11):
        mu=F(j,10)
        # projected coincidence after signed complementary ordering
        event=(a*a+b*b+2*mu*a*b)/4
        assert F(1,16)-event/4==-mu*a*b/8
        assert 0<=mu*a*b/8<=F(1,16)
for m in range(3,103):
    L=m-1
    E=F(1)
    cost=m+F(1,2)
    assert E/(16*cost)>=E/(32*L)
    assert E/(16*m)<=E/L
print('550 overlap and amplitude checks; 100 continuum cutoff ratios')
