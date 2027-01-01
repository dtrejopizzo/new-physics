# Integer comparisons for the dyadic decision and geometric sums.
from fractions import Fraction as F
count=0
for E in (3,4,16,256):
    for m in (1,31,1024,10**6):
        for a in range(12):
            r=2**a
            # use m scaled to a perfect square for rational sum check
            s=F(0)
            for b in range(24):
                i=2**b
                j=i*r
                x,y=F(i*i*j,m),F(E,i*j)
                if x<=y:
                    assert j*j<=E*m
                s+=min(x,y)
            assert s**5*r*m*m<=3**5*E**3
            count+=1
print(count,'exact dyadic sums')
