from fractions import Fraction as F
from itertools import product
for u,v,w in product(range(-3,4),repeat=3):
    d=1+u*u+v*v+w*w
    a,x,y,z=[F(i,d) for i in (2-d,2*u,2*v,2*w)]
    A=a*a+x*x+y*y-z*z
    X,Y,Z=-2*y*z,2*x*z,2*a*z
    assert A==1-2*z*z and X*X+Y*Y==4*z*z*(x*x+y*y)
    assert A*A+X*X+Y*Y+Z*Z==1
p=F(22,7)
assert (1-2*(p/80)**2)*(1-(p/40)**2/2)-(p/40)**2>F(98,100)
for D in (16,17,1024,100000,10**9):
    n=1
    while 2**(2*n*(n+1))<D:
        n+=1
    bound=(p/20)**(n+1)/2**(n*(n+1)//2)
    assert bound**4*D<=1
    print(D,n,2**n)
