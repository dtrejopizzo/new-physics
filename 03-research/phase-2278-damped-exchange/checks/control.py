from fractions import Fraction as F
def trig(t):
    s,c=2*t/(1+t*t),(1-t*t)/(1+t*t)
    assert s*s+c*c==1
    return [F(1),s,2*s*c,s*(3*c*c-s*s)]
r=[F(2,3),F(3,4),F(7,8),F(1)]
a,b=trig(F(1,20)),trig(F(1,20)+F(1,100000))
target=[sum(x**k for x in r)*a[k]/(4*b[k]) for k in range(4)]
# Integrate the Lagrange cardinal polynomials against target moments.
weights=[]
for x in r:
    poly=[F(1)]
    for y in r:
        if y!=x:
            poly=[(u-y*v)/(x-y) for u,v in zip([0]+poly,poly+[0])]
    weights.append(sum(t*p for t,p in zip(target,poly)))
assert min(weights)>0 and sum(weights)==1 and a!=b
for k in range(4):
    assert b[k]*sum(w*x**k for w,x in zip(weights,r))==a[k]*sum(x**k for x in r)/4
assert (1-3*F(1,9))/3==F(2,9)
assert 1-5*F(1,10)==F(1,2)
print('positive mixture collision at lengths 1/2,1,3/2:',min(weights)>0)
print('regular squared exponent 2/9, growing menu max noise squared exponent 1/2')
from math import comb
for n in range(2,13):
    v=[1]+[0]*(n-1)
    moments=[]
    for k in range(2*n+1):
        moments.append(v[0])
        v=[(j*v[j-1] if j else 0)+((j+1)*v[j+1] if j+1<n else 0) for j in range(n)]
    def coeff(k):
        return sum(comb(k,j)*(-1)**(j//2)*moments[k-j] for j in range(0,k+1,2))
    assert coeff(0)==1 and all(coeff(k)==0 for k in range(1,2*n))
    assert coeff(2*n)<0
print('cos times truncated exponential matches 1 through degree 2n-1 and fails at 2n for n=2..12')
