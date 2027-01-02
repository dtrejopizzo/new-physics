from fractions import Fraction as F
for m in range(3,103):
    assert F(6*m,m+1)-4==F(2*(m-2),m+1)
for q in range(1,65):
    assert F(4*q*q,64*q*q)<=F(1,16)
for j in range(1,33):
    for a in range(1,17):
        eps=F(1,1024)
        delta=2*eps
        mu=(a*a-1)*delta
        alpha=a*eps
        assert eps**2/delta*(1+(mu+delta+j*eps)/(j*alpha))<=3*alpha
print('100 moments, 64 group bounds and 512 noise balances passed')
