from fractions import Fraction as F
from itertools import product
def mul(a,b):
    x,y=a; u,v=b
    return (x*u-y*v,x*v+y*u)
def conj(a): return (a[0],-a[1])
one=(1,0); i=(0,1)
z=(F(3,5),F(4,5))
def mean(x,axis,phase):
    h=mul(phase,i if x else one)
    return (2*h[0],0) if not axis else (0,2*h[1])
terms=[]
for x,y,a,b in product(range(2),repeat=4):
    u=mean(x,a,one); v=mean(y,b,z)
    terms.append(tuple(2*x*(1-y)*r+2*y*(1-x)*s for r,s in zip(mul(u,conj(v)),mul(v,conj(u)))))
avg=tuple(sum(t,F(0))/16 for t in zip(*terms))
assert avg==(0,F(3,5))
assert mul(z,conj(z))==one
e=F(4,5)
J=e**3*e**4*F(3,4)**2/(16*(2-e))
B=1+(-(-1//J))
print(avg,J,B)
assert (B-2)*J<1<=(B-1)*J
