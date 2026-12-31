from fractions import Fraction as F
from itertools import combinations,product
# Centering does not change differences of two-step scores.
def audit(A):
 sums=sorted(set(a+b for a,b in product(A,repeat=2)))
 gap=min(y-x for x,y in zip(sums,sums[1:]))
 print('raw',A,'sum gap',gap)
 for a,b in combinations(A,2):
  assert len(set(x+y for x,y in product((a,b),A)))>=5
 return gap
d=audit((0,1,3))
assert d==1
print('Classical per pair loss floor at equal masses',F(d*d,16*9))
for n in range(1,9):
 cells={}
 for seq in product((-1,0,1),repeat=n):
  r=0; word=[]
  for x in seq:
   y=1 if r+x>=1 else -1
   r+=x-y
   word.append(y)
  assert r in (0,1) and sum(seq)==sum(word)+r
  cells.setdefault(tuple(word),[]).append(sum(seq))
 assert all(max(s)-min(s)<=1 for s in cells.values())
print('Carry check through length eight passed')
