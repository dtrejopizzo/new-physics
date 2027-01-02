from fractions import Fraction as F
from math import comb, factorial
for d in range(1,16):
    w=[F((-1)**s*comb(2*d,s),comb(2*d,d)) for s in range(2*d+1)]
    assert sum(w)==0 and sum(x*x for x in w)==F(comb(4*d,2*d),comb(2*d,d)**2)
D=1024
n=2*D
g=F('.24')
v=F(6,D)
m=-(-80*(g*g+4*v*v)//(v*v))
T=2*(m+1)/g
assert T>10**6 and m>=160 and m*v*v>=80*(g*g+4*v*v)
delta=2*n*(n+2)/sum(F(40**k,factorial(k)) for k in range(90))
I=F(comb(2*n,n),(n+1)*comb(n,D)**2)
C=F(2**n,(n+1)*comb(n,D))
assert C*C/(1-F(1,(n+1)**2))<I/10
risk=4*(I+delta)/(15000*F('.85')**2*I**2)+(2*delta/I)**2
assert risk<F('.019')
print('gaps',m,'plateau',T,'risk upper millionths',-(-risk*10**6//1))
