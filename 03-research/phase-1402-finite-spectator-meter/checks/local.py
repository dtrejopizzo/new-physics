from fractions import Fraction as F
from math import comb
r=F(-9,10)
s2=F(1,4)
P,A,B=(1+r)**2/8,(1-r*r)/8,(1-r)**2/8
C=A+(B-A)*s2
D2=(B-A)**2*s2*(1-s2)
T=2*A+B-D2/(2*C)
k2=D2/T**2+(1-D2/(2*C*T))**2
q=P+C
J=q+D2/(2*T)
K=F(3,2)
H=abs(r)/(1-abs(r)**3)
b,m,a,nu,s=5000,255,F(1,146),F(49,50),F(199,200)
assert F(1,4)<=k2<=K and a*a*K<=1
assert sum(comb(m,j)*(m-2*j)**2 for j in range(m+1))==m*2**m
for j in range(m+1):
    assert m-2*j==sum(2**i*(1-2*((j>>i)&1)) for i in range(8))
x=1-a*a*(K/3+b*J+2*K*H)
y=1-K*m*a*a/2
assert min(x,y)>0
X=s*J/q*x*x/(1+1/(m*nu*nu*a*a*b*J))
Y=s*J/q*nu*nu*y*y/(1+2*K*H*m*a*a)
assert min(X,Y)>F(112,100)
print('k squared',k2,'q',q,'J',J)
for name,v in [('X',X),('Y',Y)]:
    print(name,v,'ppm floor',v*10**6//1)
