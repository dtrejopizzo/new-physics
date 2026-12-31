from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import comb

count = 0
for weights in product(range(1,4), repeat=3):
    p = [F(w,sum(weights)) for w in weights]
    def diff(g,h):
        return sum(p[i]*p[j]*(g[j]-g[i])*(h[j]-h[i])
                   for i in range(3) for j in range(i+1,3))
    for u in combinations_with_replacement(range(4),3):
        for f in combinations_with_replacement(range(4),3):
            assert 4*diff(u,f) >= diff(range(3),u)*diff(range(3),f)
            count += 1
ratios = 0
for n in range(2,41):
    m = n//2
    for j in range(n+1):
        def mass(x):
            return comb(j,x)*comb(n-j,m-x)
        for x in range(max(0,m+j-n),min(j,m)):
            assert mass(x+1)*(x+1)*(n-j-m+x+1)==mass(x)*(j-x)*(m-x)
            ratios += 1
print(count, "covariance comparisons,", ratios, "hypergeometric ratios")
