from fractions import Fraction as F
from math import comb,isqrt
from itertools import product
def upper(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
for N in range(2,10):
    for p in [F(1,10),F(1,2),F(4,5)]:
        effective=p+F(1,N)
        for r2 in [F(1,4),F(1,16),F(1,100)]:
            # rational surrogate for min(sqrt(length),1/r^2)
            val=F(0)
            for bits in product([0,1],repeat=N-1):
                cuts=[0]+[i for i,x in enumerate(bits,1) if x]+[N]
                val+=p**sum(bits)*(1-p)**(N-1-sum(bits))*sum(min(upper(F(y-x)),1/r2) for x,y in zip(cuts,cuts[1:]))/N
            scale=min(upper(effective),effective/r2)
            assert scale/8<=val<=scale+F(1,10**10)
print('72 enumerated renewal checks')
for m in range(2,65):
    assert F(comb(2*m,m),4**m)>=F(1,3)*F(3,4)**m
# Integral lower bound for pulse, plus safe exponential factor
assert F(22,7)*2/3<F(21,10)
assert (1-F(21,1000))**100>F(1,10)
print('63 pulse normalizations')
N=100000
m=14
ratio=F(1,10**7)
miss=F(1,2**m)+F(1,4**m)
p=2*F(22,7)*m*ratio
loss=miss+upper((1+(N-1)*p)*F(4,3*N))
print('spin vacuum ceiling ppm',int(loss*10**6)+1)
assert loss<F(51,10000)
