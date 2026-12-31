from fractions import Fraction as F
# Bad-bank probability at most (27/25)^m 2^(-floor(m/5)).
for m in (128,192,256,512,1024):
    p=F(27,25)**m/2**(m//5)
    # Expected one-link deficit before conditioning.
    e=F(1,25*m)+10*p
    # E[log Y | both good] >= -(5e + 4p)/(1-2p).
    cost=(5*e+4*p)/(1-2*p)
    # exp(-100 cost) >= (1-cost)^100
    bound=(1-101*p)*(1-cost)**100
    assert 0<bound<1
    print(m,int(p*10**9)+1,int(bound*10**6))
    if m==256:assert bound>F(9,10)
# angle in [2pi/5,5pi/8], squared norm >= 1-2/5
assert F(3,5)*F(1,2)>F(1,4)
