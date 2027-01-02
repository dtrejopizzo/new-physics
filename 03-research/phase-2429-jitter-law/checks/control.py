from fractions import Fraction as F
from itertools import product
for x,y,z in product(range(-4,5),repeat=3):
    det=(y-x)*(z**4-x**4)-(z-x)*(y**4-x**4)
    assert det==(y-x)*(z-x)*(z-y)*(x*x+y*y+z*z+x*y+x*z+y*z)
for n in range(1,9):
    s=range(-n,n+1)
    v=F(sum(i*i for i in s),len(s))
    tau=sum((i*i-v)**2 for i in s)/len(s)
    assert 6*v*tau==F(sum(((x-y)*(y-z)*(x-z))**2 for x,y,z in product(s,repeat=3)),len(s)**3)
assert F(1,16)+F(1,112)==F(1,14)
print("729 polynomial tests, 8 residual identities and exponent threshold passed")
