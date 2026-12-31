# Checks

Read after the [design](../DESIGN.md). Analytic controls in the phase memo. No executable inputs.

### Exact enumeration

Python 3 standard library. Run this block with python3 -I -S -B - from the project root. Dimensionless rational checks for PAC3 only. No random sampling.

```python
from fractions import Fraction as F
from itertools import product
d=F(1,10)
cases=0
for n,c,t in product(range(3,8),[0,d,3*d],[F(1,2),F(4,5),F(1)]):
    v=0
    for x in product(range(2),repeat=n):
        a,b,*s=x
        p=(t/2)**sum(s)*(1-t/2)**(len(s)-sum(s))
        v+=abs((a-b)*t*d*p+F(2,2**n)*c*t**n*(-1)**sum(x))/2
    gap=v-t*d
    assert gap>=c*t**n/2
    assert (gap==c*t**n/2)==(c*t<=2*d)
    if t==1: assert v==(c+max(2*d,c))/2
    cases+=1
print(cases)
```
26 December 2026. Initial run failed an exact equality because integer 1 divided by 2 introduced binary floating point. Replaced it with Fraction(1). Corrected output 45, all assertions passed.
