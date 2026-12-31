from fractions import Fraction as F

# Gaussian exponential moments for u=R^(-1/2), R>=16.
# exp(2u)<=1+4u, E[(2+2cosh X)^2]<=16+32u.
for k in range(1,101):
    u=F(k,400)
    assert 1/(1-2*u)<=1+4*u
    assert 6+8/(1-u/2)+2/(1-2*u)<=16+32*u
    # E[X^2 exp(tX)]=(u+t^2 u^2)exp(t^2 u/2)
    assert 6*u+8*(u+u*u)/(1-u/2)+2*(u+4*u*u)/(1-2*u)<=64*u
    # Exact integral of squared resolvent by endpoint subtraction
    assert (1/u-1/(1+u))==1/(u*(1+u))
    # extra shift R^(4/5) dominates pi^2 sqrt(R)/2 for R>=32^10
assert F(22,7)**2/2 < F(32**3,2)
print('100 rational Gaussian moment and resolvent checks passed')
