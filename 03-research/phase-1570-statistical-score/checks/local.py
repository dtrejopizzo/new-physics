from fractions import Fraction as F
from itertools import combinations
from math import prod, comb
for n in range(1,6):
    for k in range(n+1):
        for x in range(4**n):
            a=[(x>>(2*i))&1 for i in range(n)]
            b=[(x>>(2*i+1))&1 for i in range(n)]
            signs=[i-j for i,j in zip(a,b)]
            r=signs.count(0)
            target=prod(signs)
            total=sq=count=0
            for tested in combinations(range(n),k):
                active=[j for j in range(n) if j not in tested]
                base=prod(signs[j] for j in tested)
                for mask in range(1<<len(active)):
                    z=base
                    for h,j in enumerate(active):
                        z*=1-2*b[j] if (mask>>h)&1 else 2*a[j]-1
                    total+=z
                    sq+=z*z
                    count+=1
            assert total==target*count
            assert sq*comb(n,k)==count*(comb(n-r,k) if k<=n-r else 0)
        print(n,k,max(2,2*k+1),n+3*k-(k>0),str(F(n-k,n)))
H=F(1,400)
I=H**2/(1-(F(1,2)+H)**2)
floor=1/(1+100000*I)-F(5066,10**6)
print('risk floor millionths',int(floor*10**6))
assert floor>F(1,2)
