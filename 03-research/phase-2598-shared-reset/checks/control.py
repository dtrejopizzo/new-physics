from fractions import Fraction as F
from itertools import product
C=(1,0,-1,0)
for p,z,d,x,y in product(range(4),range(4),range(4),range(2),range(2)):
    a=p+x*(z+d); b=p+y*z
    for j in range(4):
        val=sum(C[(t+a+j)%4]*C[(t+b)%4] for t in range(4))
        assert val==2*C[(x*d+(x-y)*z+j)%4]
    if x==y:
        assert ((a-b)%4,(-b)%4)==((x*d)%4,(-p-x*z)%4)
print('256 selector and origin cases')
W=F(1,64)
R=[(m*m+(m+n)**2/W)/(65536*W) for m,n in [(1,-1),(0,1),(1,1)]]
assert R==[F(1,1024),F(1,16),F(257,1024)]
print(*R)
