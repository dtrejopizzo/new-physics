from collections import Counter
from fractions import Fraction as F
from itertools import product
def scores(N,n):
    poly=Counter({0:1})
    for _ in range(n):
        poly=Counter({j:poly[j-1]+(2*N-2)*poly[j]+poly[j+1]
                      for j in range(-n,n+1)})
    assert poly[0]%2==0
    return [poly[0]//2]+[poly[j] for j in range(1,n+1)]
def value(A,c):
    n=len(A)-1
    return max([F(1,sum(A))]+[(n*c-j)/sum((k-j)*A[k] for k in range(j+1,n+1))
                              for j in range(n)])
def fill(A,c):
    count=s=0
    for j in reversed(range(len(A))):
        if s+j*A[j] <= (len(A)-1)*c*(count+A[j]) and j<(len(A)-1)*c:
            return ((len(A)-1)*c-j)/(s-j*count)
        count+=A[j]
        s+=j*A[j]
    return F(1,count)
for N,limit in [(2,7),(6,4),(20,3)]:
    for n in range(1,limit+1):
        A=scores(N,n)
        # One representative per global phase flip: first sign bit zero.
        B=Counter(abs(sum((1-2*z)*(a==0) for a,z in zip(errors,bits)))
                  for errors in product(range(N),repeat=n)
                  for bits in product((0,1),repeat=n) if bits[0]==0)
        assert A==[B[j] for j in range(n+1)]
        for i in range(50,101):
            c=F(i,100)
            assert value(A,c)==fill(A,c)
            if n==2:
                assert value(A,c)==max(2*c-1,c/(2*N-1))
        print(N,n,A,'success at 1/2',value(A,F(1,2)))
