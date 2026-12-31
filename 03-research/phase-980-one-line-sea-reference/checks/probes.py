"""Exact small-degree checks of normalization, moments and reference bound."""
from fractions import Fraction as Q
from math import comb, factorial
assert Q(7,66)-Q(2,32)-Q(1,32**2)>Q(1,32)
for n in range(1,13):
    p={j+2: (-1)**j*comb(n+2,j)*Q(factorial(n+2+j),factorial(j+2)*factorial(n+2)) for j in range(n+3)}
    assert sum(p.values())==sum(k*v for k,v in p.items())==0
    assert all(sum(v/(k+m+1) for k,v in p.items())==0 for m in range(n))
    assert p[2]*2==1
    # Integral of p(x)p(y)/(x+y) by two triangular substitutions.
    h=[Q(0)]
    for j in range(max(p)):
        h.append(Q(1,j+1)-h[-1])
    coef=sum(a*b*((-1)**j+(-1)**k)/(k+j+1) for k,a in p.items() for j,b in p.items())
    val=sum(a*b*(h[j]+h[k])/(k+j+1) for k,a in p.items() for j,b in p.items())
    loglo=sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(60))
    val+=coef*loglo+min(coef,0)*Q(3,3**121)
    L=2*(n+2)*(n+3)
    assert val>=Q(1,20*L**5)
    print(n, "lower bound OK")
