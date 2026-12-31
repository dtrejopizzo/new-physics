from fractions import Fraction as F
from math import comb
def lorenz(p,x):
    return sum(a*min(1,max(0,len(p)*x-i)) for i,a in enumerate(p))
tests=0
for r in range(1,11):
    for d in range(1,9):
        for p in [[F(1,d)]*d,[F(1)]+[F(0)]*(d-1),[F(2*i,d*(d+1)) for i in range(d,0,-1)]]:
            weights=[]
            for k in range(1,r+1):
                m,M=sorted((comb(r,k),comb(r,k-1)))
                v=lorenz(p,F(m,M))
                assert v==sum([x/M for x in p for _ in range(M)][:m*d])
                weights.append(v)
                tests+=1
            assert min(weights)==lorenz(p,F(1,r))
            assert sum(comb(r-1,k) for k in range(r))==2**(r-1)
            assert (min(weights)==1)==(d>=r*sum(x>0 for x in p))
c=1-F(1,4)*(1+F(3,4))
risk=F(1144,100000)/c**2
assert c==F(9,16) and risk<F(37,1000)
print(tests,'sector spectra checked. Calibrated risk upper',risk)
