from fractions import Fraction as F
from math import prod,factorial
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
pi=F(22,7)
beta=F('.003')
mu=F('.0004')
rank=prod(1-F(2**i,2**24) for i in range(4))
row=(1+pi*beta/2)/2
rare=15*row**24/rank+mu**2/2
p=(rare+mu)/F('3.2')
b=rare/F('.8')+12*p*p
assert p<F('.0002') and p+F('.0002')+F('.05')**2/4<F('.001')
assert 24*(2*pi*beta)**2+mu<F('.009')
G=1-(1+b/2)*(1-F(86679,10**9)+b*F('2.183'))
print('TV ceiling ppb',int(b*10**9)+1,'gain floor ppb',int(G*10**9))
for N,n,u in [(72500,68000,F('.020')),(100000,70000,F('.19'))]:
 bad=56*N/el(25)
 size=F(8,161)+bad
 assert F('.095')*(N-n-2500)-N*u/10>20
 fail=13/el(n*G)+8*N/el(20)+bad+F(2,10**8)
 print(N,'size and miss upper ppm',int(size*10**6)+1,int(fail*10**6)+1)
 assert size<F('.05') and fail<F('.05')
