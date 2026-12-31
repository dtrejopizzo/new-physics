from fractions import Fraction as F
from itertools import product
# Exact second moment for the four real shift-clock rows with independent signs.
patterns=list(product((-1,1),repeat=4))
for j,k in product(range(8),repeat=2):
    def entry(j,x):
        row,y=divmod(j,2)
        a,b=divmod(row,2)
        return (-1)**(b*x)*int(y==(x^a))
    v=sum(s[j//2]*s[k//2]*entry(j,x)*entry(k,x) for s in patterns for x in range(2))
    assert F(v,4*len(patterns))==F(int(j==k),4)
for d in (16,32,64,128):
    lam=F(1,2**(2*d))
    levels={lam*(1-F(i,4*d))/2**j for i,j in product(range(d),repeat=2)}
    assert len(levels)==d*d and min(levels)>=4*d**3*lam**2
    assert min((1-F(i,4*d))**2/2 for i in range(d))>=F(9,32)
    print(d,'distinct levels, cutoff and strong exchange passed')
print('64 sign-averaged entries passed')
