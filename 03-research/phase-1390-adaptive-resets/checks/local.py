from itertools import product
from math import isqrt
tests=0
for n in range(1,13):
    for k in range(1,n+1):
        error=0
        for path in product((-1,1),repeat=n):
            s=0
            for t,x in enumerate(path,1):
                s+=x
                if abs(s)>=k:
                    break
            error+=s*s-t
        assert error==0
        tests+=1
for n in range(2,18):
    for mask in range(1<<(n-1)):
        cuts=[0]+[i for i in range(1,n) if mask>>(i-1)&1]+[n]
        lengths=[j-i for i,j in zip(cuts,cuts[1:])]
        assert sum(isqrt(b*max(lengths)) for b in lengths)>=n
print(tests,'stopped moments and',2**17-2,'partitions')
