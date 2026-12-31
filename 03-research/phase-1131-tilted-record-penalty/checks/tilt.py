from fractions import Fraction as Q
for n in (2,3,8,64,1024):
    e=Q(1,n)
    assert Q(1,2)-e>=0
    b2=2*e**2
    optimum=4*e**2
    for x in (Q(-1),Q(0),2*e,Q(1)):
        payoff=4*x*e-x*x
        assert optimum-payoff==(x-2*e)**2
    assert optimum==2*b2
    print(e,b2,optimum)
