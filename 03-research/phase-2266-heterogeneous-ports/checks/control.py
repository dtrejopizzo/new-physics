from fractions import Fraction as F
from math import comb,prod
from itertools import product
# A uniform latent two-point control for summing complementary routes
for k in range(1,5):
    z=[[F(i+1,7) for i in range(k)],[F(6-i,7) for i in range(k)]]
    loss=F(3,5+k)
    probs={b:loss*sum(prod(x if s else 1-x for x,s in zip(row,b)) for row in z)/2
           for b in product((0,1),repeat=k)}
    assert sum(probs.values())==loss
    assert probs[(1,)*k]/loss==sum(prod(row) for row in z)/2
# Q(e_1) exponents surviving the two extreme Leibniz constraints
for d in range(1,9):
    survivors=[j for j in range(-d,d+1) if abs(d-1+j)<=d and abs(-d-1+j)<=d]
    assert survivors==[1]
    print('degree',d,'four-bank nonempty routes',(1+2*d)**4-1,
          'port settings',(1+4*d)**4-1)
# Uniform latent control, profile p=x/2+1/4. Two different increasing
# second stages have the same product integral because E[p*x]/E[p]=7/12.
assert F(1,8)+F(1,6)==F(1,2)*F(7,12)
print('complement sums, Laurent support and prefix collision OK')
