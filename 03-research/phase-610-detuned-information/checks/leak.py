from fractions import Fraction as F
from itertools import product
from math import comb
# Direct Walsh transform for common phase (-99+20i)/101.
def mul(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d,a*d+b*c)
for m in range(1,7):
    X=list(product((0,1),repeat=m))
    values=[(F(1),F(0))]
    for j in range(m):
        values.append(mul(values[-1],(F(-99,101),F(20,101))))
    masses=[F(0)]*(m+1)
    for s in X:
        a,b=(sum((-1)**sum(i*j for i,j in zip(s,x))*values[sum(x)][c] for x in X)/len(X) for c in range(2))
        masses[sum(s)]+=a*a+b*b
    assert masses==[F(comb(m,j)*100**j,101**m) for j in range(m+1)]
    print(m,'degree m-1 or below',1-masses[-1])
q=F(1,4)
e=F(1,1024)
upper=2*q*2*F(1,400)
lower=q*q*(1-F(1,50)-24*e)**2/(q+8*e)
assert lower>F(11,50) and upper==F(1,400)
print('two upper',upper,'four lower',lower)
