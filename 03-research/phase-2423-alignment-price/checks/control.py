from fractions import Fraction as F
from itertools import product
for v in product((-1,0,1),repeat=8):
    def z(i,j):
        return v[i]*v[j+4]-v[j]*v[i+4]
    assert z(0,1)*z(2,3)==z(0,2)*z(1,3)-z(0,3)*z(1,2)
for m in range(2,5):
    phases=list(product(range(4),repeat=m))
    for i,j,k,l in product(range(m),repeat=4):
        counts=[0]*4
        for a in phases:
            counts[(a[i]-a[j]-a[k]+a[l])%4]+=1
        assert counts[1]==counts[3]
        off=F(counts[0]-counts[2],len(phases))-int(i==j and k==l)
        assert off+int(i==j==k==l)==int(i==k and j==l)
for i in range(1,50):
    s=F(i,100)
    assert (4*s/(8*s+3)<2*s/(6*s+1))==(i<25)
print("6561 minors, dual dimensions 2 to 4 and 49 exponent comparisons passed")
