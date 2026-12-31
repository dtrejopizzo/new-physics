from fractions import Fraction as F
from math import comb
K,P=39000,4000
R=K-P
n=R//2
e=F('.004')
def cdf(M):
    return F(sum(comb(M,j)*comb(K-M,P-j) for j in range(7)),comb(K,P))
bad=cdf(141)
power=cdf(20)
risk=(F(2,n)+e*e)/(1-e)**2
print('false pass upper millionths',bad*10**6//1+1)
print('power lower millionths',power*10**6//1)
print('risk',risk)
assert bad<F('.01') and power>F('.99') and risk<F('.000132')
for k in range(8):
    Q=[F(90+5*j,1000) for j in range(8)]
    diff=sum((-1)**j*comb(7,j)*x**k for j,x in enumerate(Q))
    assert (diff==0)==(k<7)
    print(k,diff/64)
