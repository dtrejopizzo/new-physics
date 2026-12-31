from fractions import Fraction as F
c,d=F(3,5),F(4,5)
A2=4
S=2+d
y=A2/d**2
x=F(68092,100000)
# Global affine minorant via positive-coefficient polynomial and convex reciprocal
p=sum(x**j/(2*j-1) for j in range(1,41))
dp=sum(j*x**(j-1)/(2*j-1) for j in range(1,41))
assert p<y
v=S*S/(1-p/y)+A2*(1-x)
slope=S*S*dp/y/(1-p/y)**2-A2
low=min(v+slope*(t-x) for t in (0,1))/(4*c*c)
upper=F(4608925,598328)
print('normalized lower floor ppm',int(low*10**6))
print('relative savings ceiling ppm',int(10**6*(1-low/upper))+1)
assert low>F(7328,1000)
assert 1-low/upper<F(49,1000)
