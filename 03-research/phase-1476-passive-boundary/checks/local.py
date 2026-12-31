from fractions import Fraction as F
P,Q,H=F(56,625),F(87,1250),F(1,25)
for r in [F(1,2),F(3,5),F(2,3),F(7,10)]:
    w=(1+r)/2
    A=Q+(P-Q)*w
    B=P-(P-Q)*w
    t=(1-w)*A/(w*B)
    g=w+(1-w)*t
    C=2*(A+B*t*t)/(H*g)**2
    m=4000
    risk=C/(100000-m)+((1-t)/(2*g))**2*(1-r*r)/m
    risk+=(P-Q)*(1-t*t)*F(14,1000)/(96000*(H*g)**2)
    assert risk<F(177,100000)
    assert C==2/H**2/(w*w/A+(1-w)**2/B)
    assert A*(1-t*t)<=2*(A+B*t*t)
    print('floor',r,'second weight',t,'constant',C,'paid risk',risk)
    if r==F(1,2):
        assert C==F(17531,105)
        # Probability of too few odd trials via fourth moment
        n=100000
        tail=F(n+3*n*n//16,7500**4)
        err=(1-r*r)/40000+tail/4
        assert err<F(45,10000)**2
        assert F(528,472*n)<F(34,10000)**2
        assert C/n+3*(P-Q)*(1-t*t)*F(45,10000)/(n*(H*g)**2)+(F(34,10000)/g+(1-t)*F(45,10000)/(2*g))**2<F(171,100000)
assert F(7324,3*96000)<F(16,100)**2

