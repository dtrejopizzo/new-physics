from fractions import Fraction as Q
from itertools import product
total=0
for m in range(3,9):
    f=[Q(1,2**j) for j in range(m)]
    for ratios in product((0,Q(1,8),Q(1,4)),repeat=m-1):
        k=[x*y for x,y in zip(f,ratios)]
        levels=sorted([f[-1]]+[x+s*y for x,y in zip(f,k) for s in (-1,1)])
        for r in range(m):
            assert levels[r]<=Q(5,4)*2**r*f[-1]
        if max(k):
            j=k.index(max(k))
            other=levels.copy()
            other.remove(f[j]+k[j])
            assert min(abs(f[j]+k[j]-z) for z in other)>=max(k)
        for q in range(m):
            assert sum((1 if i==m-1 else 2) for i,x in enumerate(f) if x<2**q*f[-1])<=2*q
        total+=1
print(total,'paired spectra including zero and mixed splittings')
