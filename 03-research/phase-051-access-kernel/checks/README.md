# Checks

Read after the [design](../DESIGN.md). Analytic rank, endpoint, canonical-domain and access checks in the proof.

Independent internal review checked the trace-norm maximization including nonzero decision means and rank loss, and the common observable requirement for the direct sum. It suggested the energy-matched width scaling. The following binary64 arithmetic checks the displayed ceilings and the probability bound. Inputs are analytic. No random sampling.

```python
from math import sqrt, pi, exp
for k in (0, 1, -1):
    c = complex(k,1)/sqrt(1+k*k)
    v = sqrt((1+abs(c.real))/2)
    print(k,(1+v)/2,0.5+sqrt(2/pi)*(1+abs(c.real))/4)
print(4*exp(-5))
```
