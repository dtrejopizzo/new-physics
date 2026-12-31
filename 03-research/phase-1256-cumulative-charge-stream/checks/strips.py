from fractions import Fraction as F
from itertools import product
from math import comb
count=0
for d,B,H in product([3,9,27,81],[2,5,11],[1,2,4]):
    for q in range(-H,d+H):
        top=max(sum(abs(B*q-(B-b)*l)<=B*H for l in range(d)) for b in range(B+1))
        cap=d if q<=2*H else min(d,1+(4*d*H)//q)
        assert top<=cap
        count+=1
print('Fixed multiplicity sectors checked',count)
# Exact second moment of the centered empirical cumulative count
for N in range(2,17):
    for k in range(1,N):
        for m in range(1,N+1):
            var=sum(F(comb(k,j)*comb(N-k,m-j),comb(N,m))*(F(j,m)-F(k,N))**2
                    for j in range(max(0,m+k-N),min(k,m)+1))
            assert var==F(k*(N-k)*(N-m),N*N*m*(N-1))
            assert var<=F(1,4*m)
print('Subset variance checks through sixteen slots')
