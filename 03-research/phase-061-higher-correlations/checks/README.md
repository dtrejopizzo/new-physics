# Checks

Read after the [design](../DESIGN.md). Analytic controls in the phase memo. No executable inputs.

### Exact enumeration

26 December 2026. Python 3 standard library, rational arithmetic, no randomness, dimensionless. Run with python3 -I -S -B - on the following input. Nine cases passed. At c=1/5 and η=4/5 the two TV distances were 2/25 and 18/125. This checks HCR2 only.

```python
from fractions import Fraction as F
from itertools import product
words=list(product(range(2),repeat=3))
d=F(1,10)
for c,eta in product([0,d,2*d],[F(1,5),F(4,5),1]):
 diff={x:F((x[0]-x[1]),2)*(d+c*(1-2*x[2])) for x in words}
 assert min(F(1,8)-abs(z)/2 for z in diff.values())>0
 out={y:sum(z*eta**sum(y)*(1-eta)**(sum(x)-sum(y)) for x,z in diff.items() if all(i>=j for i,j in zip(x,y))) for y in words}
 def tv(a,b):
  return sum(abs(sum(z for x,z in out.items() if (x[a],x[b])==w)) for w in product(range(2),repeat=2))/2
 assert tv(0,1)==eta*d
 assert sum(map(abs,out.values()))/2==max(tv(0,1),tv(0,2))==eta*d+eta**2*max(c-d,0)
 print(c,eta,tv(0,1),tv(0,2))
```
