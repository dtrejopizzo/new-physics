from fractions import Fraction as F
for i in range(1,101):
    x=F(i,100)
    p=x/(1+x)
    assert p/(1-p)==x and x/2<=p<=x
    for L in (2,5,10,100):
        tau=L**2
        assert L*L<=tau and F(tau,L)**2>=tau
        delta=F(1,2**L)
        c=F(1,50)
        rate=c*delta/(12*tau)
        assert 2*c*delta-12*rate*tau==c*delta
print("100 conditional odds and 400 loss/log-budget checks passed")
