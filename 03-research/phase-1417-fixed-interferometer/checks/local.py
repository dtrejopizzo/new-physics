from fractions import Fraction as F
from itertools import product
eta=F(9801,10000)
gamma=F(98505,100000)
lo,hi=F(89,100),F(91,100)
epsilon=F(1,10**7)
atom=((1-hi)/2)**4/8
assert atom*eta/2>=epsilon
assert F(17,10)**2<3 and F(3,2)**2>2
Dmin=F(17,10)*(lo+lo**2)/16
assert gamma*Dmin/4>F(1,25)
cut=F(1,10000)
gap=min(cut**2/2,(F(1,25)-F(3,100))**2)
cert=gap*epsilon/96
print('atom',atom,'support',epsilon,'mismatch',gap,'per slot',cert)
assert cert>F(5,10**18)
# Ordered local transfers of one unit of number have unique source and sink.
for n in range(2,9):
 shifts={tuple(int(i==k)-int(j==k) for k in range(n)) for i,j in product(range(n),repeat=2) if i!=j}
 assert len(shifts)==n*(n-1)
print('shift enumeration 2 through 8 OK')
