from fractions import Fraction as F
from math import comb
p=F(1,4)
n=0
for m in range(1,65):
    for k in range(m+1):
        x,y,z=[comb(k,j)*(1-p)**j*p**(k-j) for j in range(3)]
        c=(1-F(k,m))*p**(k+1)+F(k,m)*p**(k-1)
        if m==1:
            assert c==p*x+(1+p)*y
        else:
            e=F(k*(m-k),m*(m-1))*(1-p)**2*p**(k-1)
            assert e==(1-p)*y/m-2*p*z/(m*(m-1))
            assert c-e==p*x+2*p*y/m+2*p*z/(m*(m-1))
        n+=1
assert F(999,32000)-F(10,1000)>F(1,64)
print(n,'sector identities and dilute floor OK')
