from fractions import Fraction as F
from itertools import product
count=0
for i,j,k,l in product([F(t,8) for t in range(1,9)],repeat=4):
    if i>=j and k>=l and i<=2*k and k<=2*i:
        assert i*l+j*k<=2*(i*j+k*l)
        a,b=F(1,16)+i*j,F(1,16)+k*l
        assert (a+b)/(a*b)<=32
        count+=1
for t in range(1,100):
    s=F(t,200)
    p=max(4*s+F(3,2),2*s+2)
    assert p/2-F(3,4)>=2*s
    assert (2*s<=F(3,4))==(t<=75)
print(count,'oriented configurations and 99 smoothness values passed')
