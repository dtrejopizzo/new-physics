from fractions import Fraction as F
from math import isqrt,factorial
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(70))
q=F(9702,10000)
N=40000
n=N//2
r=F(15,100)
l=F(47,100)
u=1-l
emin=F(95,100)
g=l/(1-u*emin)
d=F(625,1000)*F(198,100)/2
# N-scaled errors, use minimum count event
pi=q*q*(l*emin)**2
k=3300
beta=4*tail((n*pi-k)**2/(2*n*pi))
margin=F(5,100)
bad=beta+2*tail(k*margin**2)
D=g*d-margin
V=F(N,4*k)/D**2+N*(1-g)**2*bad
s00=F(7375,10000)-2*(1-g)*F(7,10)
W0=root(F(4*N,k)*(1-s00))
W1=root(F(4*N,k)*(1-F(7375,10000)))
state=((W0+(1-g)*W1+2*r*root(V))/g)**2+4*N*r*r*beta
p=(root(V)*(1-l*emin)+root(F(1,2)))**2
eta=(((1-l*emin)*root(V)+(1-g)/(l*emin)*root(F(1,2)))/(l*emin))**2
print('g',g,'bad ppt upper',int(bad*10**12)+1)
for key,v in [('vacancy',V),('state',state),('occupation',p),('efficiency',eta)]:
    print(key,'scaled upper thousandths',int(v*1000)+1,'rms ppm upper',int(root(v/N)*10**6)+1)
assert n*pi>k and D>0 and state<31 and eta/N<F(25,1000)**2
