from fractions import Fraction as F
from itertools import product
for v in product((-1,0,1),repeat=8):
    def z(i,j):
        return v[i]*v[4+j]-v[j]*v[4+i]
    assert (z(0,1)*z(2,3))**2<=2*(z(0,2)**2+z(0,3)**2)*(z(1,2)**2+z(1,3)**2)
for j in range(-100,101):
    t=F(j,10)
    x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert x*x+y*y==1
    assert (x*x-y*y)**2+(2*x*y)**2==1
    assert (x*x+y*y-1)**2==0
assert (F(7,5)-3*F(1,50))/4>F(1,3)
print("6561 minor bounds, 201 lock phase identities and contrast margin passed")
