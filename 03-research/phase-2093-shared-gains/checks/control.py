from fractions import Fraction as F
from math import prod
for k in (0,1,2,4,8):
    n=2*k+1
    t=[F(3,5)+F(2*i,5*n) for i in range(n+1)]
    b=[sum(prod((-z-y)/(x-y) for y in t if y!=x) for z in t)/(n+1) for x in t]
    e=F(1,4*(n+1)*max(map(abs,b)))
    u=[(1-e)/(n+1)+e*v for v in b]
    assert min(u)>0 and sum(u)==1
    for j in range(n+1):
        assert sum(w*x**j for w,x in zip(u,t))==sum(x**j for x in t)/(n+1)*(1-2*e)**(j%2)
    print(k,e)
assert F(59517,100000)**2*F(96,100)>F(34,100)
s=F(19,20)
def check(l,y):
    assert 1-l<=y and ((1-l)**2+(1-l*l)/8)<=s*y*y
    return 1/(1-y)
a=check(F(34,100),F(76,100))
b=check(F(57,100),F(55,100))
c=check(F(595,1000),F(53,100))
V=a**3*b*c**2
assert V<729
L=24
assert 5*F(66,100)**(L+1)<F(16,100000)
print("second moment",V,"mean pilots",5*8*s/(1-s)+2,"max pilots",5*8*L+2)
print("mean long paths",1+2*(3*8*s/(1-s)+1))
