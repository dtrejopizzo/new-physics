from fractions import Fraction as F
from math import factorial
# homogeneous quadratic in the two conditional fringe means
for x,y in ((1,0),(0,1),(1,1)):
    assert x*y-x*F(x+y,2)==F(x*(y-x),2)
s=F(98,100)**2
p=s/2
assert F(317,1000)**2>2*(1-F(19,20))
V=p/2+(F(2,5)*s)**2*F(317,8000)
H2=(10+6*F(19,20))/16
assert H2==F(98125,100000)
r2=(F(2,5)*s*F(975,1000))**2*H2
n,T=6250,50000
z=n*r2/32
u=4*V/(n*F(3,4)**2*r2)+8/sum(z**i/factorial(i) for i in range(60))
u+=8*T*(F(22,7)/(200000-F(3,1000)))**2
print('joint risk upper ppm',int(u*10**6)+1,'ideal information',T*F(4,5)**2/8)
assert u<F(216,100000)
