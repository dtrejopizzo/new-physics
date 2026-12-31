from fractions import Fraction as F
from itertools import product
rows=[(1,)+s for s in product((-1,1),repeat=3) if s[0]*s[1]*s[2]==1]
assert len(rows)==4
for a,b in product(rows,repeat=2):
    assert sum(i*j for i,j in zip(a,b))==4*(a==b)
n=100000
t2=F(3,16)
bias=F(4,10**7)
lo=4/(n*t2/(1-F(1415,10000))+2000)-bias
hi=4/(n*t2)+4*F(5,1000)**2/t2+bias
assert lo>F(167,10**6) and hi<F(75,10**5)
print('orthogonal rows, lower',lo,'perturbed upper',hi)
