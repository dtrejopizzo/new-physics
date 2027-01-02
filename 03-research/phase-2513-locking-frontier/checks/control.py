from fractions import Fraction as F
from itertools import product
# Per group signed high C and A changes. Minimum particles on each endpoint.
changes=[]
for h,j in product(range(-4,5),repeat=2):
    if abs(h)+abs(j)>4:
        continue
    changes.append((h,j,2*abs(h)+2*max(h,0)+4*max(j,0)))
count=0
for (h,j,p),(g,k,q) in product(changes,repeat=2):
    if h+2*j+g+2*k or p+q>=8:
        continue
    grade=h+2*j
    assert h==(grade if abs(grade)==1 else 0)
    count+=1
assert F(99,100)**2>=F(39,40)
assert 2*F(9,10)**2-1==F(62,100)
for k in range(2,101):
    A=F(1,k**4)
    B=F(1,k**2)
    assert min(F(1,k)**2,B)==k*k*A
    assert min(F(1,k**3)**2,B)<=A
print('Low signed transition classes',count,'scale pairs',99)
