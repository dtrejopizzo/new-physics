from fractions import Fraction as F
from itertools import product
for a in (F(1,8),F(4,5)):
    p=[(1+a)/2,(1-a)/2]
    for i,j in ((0,1),(1,2),(0,2)):
        assert sum((-1)**(s[i]+s[j])*p[s[0]]*p[s[1]]*p[s[2]] for s in product(range(2),repeat=3))==a*a
    print(a,a*a)
W=F(1,64)
def weight(b): return b*min(1,(b-1)*W)
D=sum(map(weight,(1,9,65)))
assert D==F(529,8)
for b in range(2,201):
    assert 1/(b*W)+1/(b*(b-1)*W**2)<=2/(W*weight(b))
print(D,'199 weights')
