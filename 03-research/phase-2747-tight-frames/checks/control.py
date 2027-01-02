"""Exact coefficient and remainder checks, no sampled continuum."""
from fractions import Fraction as F
f=F(111598,100000)
q=1/(2*f-1)
assert q<F(812,1000)
# A pair has Hilbert-Schmidt input norm at most sqrt(2).
tail=F(3,2)*q**161/(1-q)
assert tail<F(3,10**14)
print("ratio upper",q,"160 terms error below 3e-14 per pair")
# Test block trace weights in the derivative bound,
# saturating the allowed skew contribution with one sign.
for i in range(2):
    for j in range(2):
        for a in range(1,11):
            for b in range(1,11):
                t,u=F(a,10),F(b,10)
                p=2*f-t-u
                d=(t*i+u*j+p*(i+j)-u*i-t*j)/4
                assert d==((f-u)*i+(f-t)*j)/2
                assert d>=(f-1)*(i+j)/2
print("400 derivative identities")
