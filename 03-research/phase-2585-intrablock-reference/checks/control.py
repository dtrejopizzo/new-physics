from fractions import Fraction as F
from math import factorial
from itertools import product
d,n=128,25000
a=F(4,5)
for x in product(range(2),repeat=2):
    for y in product(range(2),repeat=2):
        if x!=y and sum(x)==sum(y):
            assert set((x,y))=={(1,0),(0,1)}
            assert (x[0]^y[0])*(x[1]-y[1])==x[1]-y[1]
m=F(1,8*d*d)
assert 1-a*a>0
# odd partial sum lower bounds exp(-z) for z positive
z=n*m/(1-m)
lo=2*sum((-z)**i/factorial(i) for i in range(10))
s=F(98,100)**2
r=a*s*F(975,1000)/2
R=r*r*F(95,100)
v=8*(s/2)**2
L=5
t=n*R**2/(8*(v+L*R/6))
u=v/(n*R**2)+2*L*v/(n*n*R**3)+8*(L**2*v/n**3+3*v**2/n**2)/R**4
u+=4/sum(t**i/factorial(i) for i in range(60))
u+=8*50000*(F(22,7)/(200000-F(3,1000)))**2
print('risk upper ppm',int(10**6*u)+1,'lower ppm',int(10**6*lo),'ratio ppm',int(10**6*u/lo)+1)
assert lo>F(165,100) and u<F(6,1000)
