from fractions import Fraction as F
from math import factorial
from itertools import product
from collections import Counter
signs=list(product((-1,1),repeat=4))
local={(a*c,a*d,b*c,b*d) for a,b,c,d in signs}
assert local=={s for s in signs if s[0]*s[1]*s[2]*s[3]==1}
for s in signs:
    for x,y in product(range(2),repeat=2):
        hits=Counter()
        for side,g,r in product(range(2),range(2),(-1,1)):
            if side==0:
                hits[(r if x==g else 0,r*s[2*g+y])]+=1
            else:
                hits[(r*s[2*x+g],r if y==g else 0)]+=1
        assert all(hits[r,r*s[2*x+y]]==2 and hits[r,0]==hits[0,r]==1 for r in (-1,1))
def expbound(x,b):
    assert sum(x**j/F(factorial(j)) for j in range(64))>b
for eta in [F(80,100),F(88,100)]:
    q=eta*F(98,100)
    V=q*q
    r=F(1415,1000)
    c=1-2*(F(62,1000)/V)**2
    score=V*c/r-F(2,1000)
    assert r*r>2
    assert score>F(42,100)
    assert 2*r*F(12,1000)/V<F(56,1000)
    if eta==F(88,100):
        assert score+(1-q)**2/2>F(525,1000)
    else:
        assert (2/q-1)**2>2
    print("efficiency",eta,"zero score floor",score,"plus score floor",score+(1-q)**2/2)
expbound(F(25,4),500)
expbound(F(18),60000000)
assert F(1,8)<F(354,1000)**2
