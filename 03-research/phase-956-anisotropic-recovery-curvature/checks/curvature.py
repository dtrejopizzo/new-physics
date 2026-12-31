from fractions import Fraction as F

# Weighted orthogonal axes versus three equal-weight directions
# of pairwise inner product 1/4. Their weighted Gram matrices
# share eigenvalues since the second has constant diagonal/off-diagonal.
weights = [F(1,2), F(1,4), F(1,4)]
diag, off = F(1,3), F(1,12)
assert [diag+2*off, diag-off, diag-off] == weights
v1 = sum(x*x for x in weights)
v2 = 3*F(1,9) + 6*F(1,9)*F(1,4)
assert (v1,v2)==(F(3,8),F(1,2))
t=F(1,10)
assert t <= min(v1,v2)/2
assert F(2,16**2) < F(3,32)**2
def lead(v):
    return F(1,2)+3*t*t/(16*v)
lower=lead(v1)-t**3/(32*v1**2)
upper=lead(v2)+3*t**3/(32*v2**2)
assert 1 > lower > upper > 0
print("bias",t,"success",(1+t)/2)
print("variances",v1,v2)
print("orthogonal root lower",lower)
print("tilted root upper",upper)
print("squared fidelity gap at least",lower**2-upper**2)
