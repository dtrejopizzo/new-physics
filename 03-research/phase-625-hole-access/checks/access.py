from fractions import Fraction as F
for x,y in [(F(1,5),F(4,5)),(F(1,3),F(1,3)),(F(0),F(4,5))]:
    p=(x+y)/2
    d=(x-y)/2
    J=p-d*d/p
    assert J==2*x*y/(x+y)
    assert 1-J==((1-x)*(1-y)+d*d/p)/(1-p)
    # residual loss along balanced real superposition
    r=2*(1-x)*(1-y)/(2-x-y)
    for c,s in [(F(3,5),F(4,5)),(F(5,13),F(12,13))]:
        prob=1-r*c*c
        assert 1-r*s*s+(r*c*s)**2/(1-prob)==1
        assert 1-r*s*s-(r*c*s)**2/prob==(1-r)/prob
    print('access',x,y,'J',J,'collision',J/4,'residual eigenvalue',r)
