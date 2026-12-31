from fractions import Fraction as F
from math import factorial,comb
N=100000
W=1920
lam=F(24,1000)
x=lam**2/2
# exp(x)-1 <= x/(1-x)
assert W*lam-N*F(4,5)*x/(1-x)>23
def exp_lower(z):
    return sum(F(z)**i/factorial(i) for i in range(80))
extra=16/exp_lower(23)+8*N/exp_lower(100)
assert F(17594339,10**12)+extra<F(176,10**7)
for w in range(1,8):
    a=[1]
    for n in range(1,19):
        a=[v+t if abs(2*j-n)<=w else 0 for j,(v,t) in enumerate(zip(a+[0],[0]+a))]
        assert all(0<=v<=comb(n,j) for j,v in enumerate(a))
        assert a==a[::-1]
        assert sum(a)==sum(all(abs(2*bin(k&((1<<i)-1)).count("1")-i)<=w for i in range(1,n+1)) for k in range(1<<n)) if n<=9 else True
print('Exact path counts through nine. Width',W+1,'extra risk below',int(extra*10**12)+1,'trillionths')
