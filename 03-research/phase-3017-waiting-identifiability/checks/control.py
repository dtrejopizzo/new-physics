from fractions import Fraction as F
from itertools import combinations
from collections import Counter
# Exact endpoint aliases as exponent multisets in units of the phase gap.
for m in range(4,15):
    x=[0,0,1,1]+[0]*(m-4)
    y=[1,1,0,0]+[0]*(m-4)
    for j in range(m+1):
        def poly(a):
            return Counter(sum(z) for z in combinations(a,j))
        assert poly(x)==poly(y)
print("all weight polynomials match for M=4..14")
eps=F(7,10**8)
def costs(m):
    if m<2:return F(0),F(0)
    n=m-2
    mean=5*eps*n*(n+1)/(2*m)
    squares=25*eps**2*n*(n+1)*(2*n+1)/6
    return mean,squares*F(m,2*(m-1))
a=max(costs(m)[0] for m in range(501))
b=max(costs(m)[1] for m in range(501))
risk=F(1592939,10**9)+b
assert risk<F(4,100)**2
upper=risk+2*F(4,100)*a+a*a
print("mean bound",a,"spread charge",b)
print("upper risk in trillionths",upper*10**12//1+1)
assert upper<F(1604,10**6)
