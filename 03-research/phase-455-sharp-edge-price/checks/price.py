from fractions import Fraction as F
# Verify rational cumulative transfer inversion for a single matched pair.
for eps in [F(1,2),F(1,10),F(1,10**16)]:
    lam=1-eps
    for i in range(101):
        u=F(i,100)
        z=(eps+lam*u)/(eps*(1-lam*u))
        assert (eps*(z-1))/(lam*(1+eps*z))==u
        assert lam/(1-lam*u)+lam/(eps+lam*u)==lam*(1+eps)/((1-lam*u)*(eps+lam*u))
print('303 cumulative response identities passed')
# B=1-t^2, duration 2, A=16/15, Lipschitz constant 2.
A=F(16,15)
ratio=F(2,9)/(A*A/8)
assert ratio==F(25,16)
# k=2A/pi, k>2A/(22/7). A safe edge width d=1/8.
k=2*A/F(22,7)
d=F(1,8)
assert 4*2**4*d**3<=k*k
assert F(2,9)>A*A/8+k*k*d/32
print('polynomial to infimum ratio',ratio)
