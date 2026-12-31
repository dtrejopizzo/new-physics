from fractions import Fraction as F
from math import factorial
from itertools import combinations
for k in range(3,11):
    a=[F(2**j,2**k-1) for j in reversed(range(k))]
    A=[[j*x**(j-1) for x in a] for j in range(1,k+1)]
    det=F(1)
    for i in range(k):
        det*=A[i][i]
        for j in range(i+1,k):
            r=A[j][i]/A[i][i]
            A[j]=[x-r*y for x,y in zip(A[j],A[i])]
    v=factorial(k)
    for x,y in combinations(a,2):
        v*=y-x
    assert det==v and v!=0
u=[F(1)]
for r in [F(2,3)]*4+[F(3,8)]*4:
    u.append(u[-1]*r)
q=u.pop()
a=[x*(1-q)/sum(u) for x in u]
def power(j):
    return sum(x**j for x in a)/(1-q**j)
assert power(1)==1 and power(2)==F(3041205735,12748189193)
b=F(1,5)
for j in range(1,11):
    block=sum(b*x*(2*x*x)**(j-1)*x for x in a)
    assert block/(1-q**(2*j))==b*2**(j-1)*power(2*j)
for n in range(1,20):
    z=F(n,20)
    for m in range(-20,21):
        t=F(m,20)
        assert (abs(t-z)+abs(t+z))/4>=z/2
        assert (1-t*t)*(1-z*z)<=1-z*z
print('8 Jacobians, 10 commutator power identities, 779 recovery comparisons passed')
