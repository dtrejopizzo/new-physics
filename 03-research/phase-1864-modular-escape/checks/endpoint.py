"""Exact checks of the pair cancellation and conservative existence bounds."""
from fractions import Fraction as F

rho = F(2,5)
h = (F(1), -rho)
y = [(9*h[j]+5*h[1-j])/56 for j in range(2)]
assert min(y)>0 and sum(y)==sum(h)/4
for sign in (1,-1):
    b = ((3,sign),(sign,3))
    r = [[sum((F(18,5)*(i==k)-b[i][k])*y[k]*b[j][k]
              for k in range(2)) for j in range(2)] for i in range(2)]
    assert r[0][1]==0 and r[1][0]==-sign*F(9,25)
    assert (r[0][0],r[1][1])==(F(1,5), -rho/5)
print('pair seed', *y, 'upper entry 0')
assert F(81,25)+1-2*rho+rho**2==F(18,5)
for exponent in (20,30,40):
    k=2**exponent
    levels=exponent
    h0=1/(1-rho**levels)
    assert sum(h0*rho**j for j in range(1,levels))<1
    eta=(F(64,k-2)+h0*rho**levels)/5
    gamma_min=1/(1+2*eta)
    fmax=rho*h0+eta
    f_upper=F(81,25)+20*eta+1-2*rho*gamma_min+fmax**2+eta
    lower=6-f_upper
    assert lower<F(12,5) and lower>F(12,5)-F(1,10**(exponent//10))
    print('log2(n)',k,'levels',levels,'loss above',int(lower*10**7),'/ 10000000')
