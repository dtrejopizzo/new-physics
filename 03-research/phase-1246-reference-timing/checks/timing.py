from fractions import Fraction as F
from math import factorial
N=100000
p=F(4,5)
target=F(176,10**7)
a=F(22,10**14)
err=8*317/sum(F(35)**j/factorial(j) for j in range(90))
upper=F(17594339,10**12)+a*N/4+err
assert upper<target
b=F(81,10**14)
s=sum(min(t,N-t)**2 for t in range(1,N+1))
J=p*N-b*p**2*(1-b*p*N*N)*s
x=F(314159,100000*1392)
r=x*x-x**4/12
lower=r+(1-r/2)/(1+J)
print('Risk trillionths midpoint upper',int(upper*10**12)+1,'all slots lower at higher noise',int(lower*10**12))
assert lower>target
for n in range(1,41):
    for k in range(1,n+2):
        assert sum(t*t-(t-n)**2 for t in range(k,n+1))==n*(n-k+1)*k
