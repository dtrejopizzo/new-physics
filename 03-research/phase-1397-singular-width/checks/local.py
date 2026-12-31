from fractions import Fraction as F
from math import prod
for k in (1,2,4,8,16,32,64):
    t=[F(1,3)+F(j,6*k) for j in range(2*k+1)]
    a=[(-(1-u)/u)**k*u**(2*k)/prod(u-v for v in t if v!=u) for u in t]
    assert a==a[::-1] and sum(a)==1
    for x,y in [(1,0),(1,1),(1,64),(3,7),(1000,1)]:
        den=[(1-u)*x+u*y for u in t]
        assert sum(i/j for i,j in zip(a,den))==F((x*y)**k,1)/prod(den)
def mul(u,v):
    a,b,c,d=u
    e,f,g,h=v
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
q=(1,0,0,0)
for v in [(1,1,0,0),(1,0,0,1),(1,-1,0,0),(1,0,0,-1)]:
    q=mul(q,v)
assert q[0]==2 and sum(x*x for x in q)==16
print('35 filter identities through degree 128 and normalized spin trace 1/2')
