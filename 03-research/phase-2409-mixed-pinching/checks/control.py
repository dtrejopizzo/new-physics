from fractions import Fraction as F
from math import comb, factorial
for d in range(1,50):
    for j in range(-d,d+1):
        assert (d+j)*(d-j+1)-(d-j)*(d+j+1)==2*j
D=1024
n=2*D
g=F('.24')
v=F(6,D)
m=-(-60*(g*g+4*v*v)//(v*v))
T=2*(m+1)/g+2
assert m>=120 and m*v*v>=60*(g*g+4*v*v)
delta=2*n*(n+2)/sum(F(30**k,factorial(k)) for k in range(85))
I=F(comb(2*n,n),(n+1)*comb(n,D)**2)
p=2*T/10**10
risk=4*(I+delta+p)/(15000*F('.85')**2*I**2)+(2*(delta+2*p)/I)**2
assert risk<F('.021')
print('gaps',m,'duration',T,'risk upper millionths',-(-risk*10**6//1))
