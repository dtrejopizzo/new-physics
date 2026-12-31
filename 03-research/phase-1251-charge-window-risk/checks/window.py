from fractions import Fraction as F
from math import comb
# Prior outward enclosures in units 10^-14, LS1250B.
neutral_lower,neutral_upper=1760001976,1760001995
next_upper=1759989483
target=1760000000
assert neutral_lower>target>(neutral_upper+next_upper)/2
print('Two-weight upper in units 1e-14',(neutral_upper+next_upper)//2)
for n in range(9):
    for m in range(1,7):
        for d in range(1,9):
            for j in range(n+m+1):
                h=[F(comb(n,j-k)*comb(m,k),comb(n+m,j)) if 0<=j-k<=n else F(0) for k in range(m+1)]
                assert sum(h)==1
                z=[sum(h[k] for k in range(m+1) if 0<=s-k<d)/d for s in range(m+d)]
                assert sum(z)==1
                assert sum(z[m:d])==F(max(0,d-m),d)
                if m==1:
                    assert z[0]==h[0]/d and z[-1]==h[1]/d
print('Hypergeometric window identities checked for n=0..8, m=1..6, D=1..8')
