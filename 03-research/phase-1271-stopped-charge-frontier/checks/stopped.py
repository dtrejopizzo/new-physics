from fractions import Fraction as F
from math import comb
weights=tilts=0
for n in range(1,32):
    for i in range(n+1):
        for k in range(i+1):
            for h in range(n-i+1):
                a=F(comb(n,k+h),2**n)*F(comb(i,k)*comb(n-i,h),comb(n,k+h))
                assert a==F(comb(i,k),2**i)*F(comb(n-i,h),2**(n-i))
                weights+=1
for i in range(10):
    t=F(i,10)
    c=1-t
    for j in range(i,10):
        alpha=F(j,10)
        for k in range(9):
            q=F(k,4)
            for l in range(-8,9):
                s=F(l,3)
                z=s+c*q
                assert 2*(z*z-s*s)/c-2*q*q==4*s*q-2*t*q*q
                y=s+(alpha-t)*q
                assert y+(1-alpha)*q==z
                assert alpha-t+1-alpha==c
                tilts+=1
print(weights,"conditional weights,",tilts,"Gaussian tilt and continuation identities")
