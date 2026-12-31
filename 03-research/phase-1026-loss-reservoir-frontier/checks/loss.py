from fractions import Fraction as F
from itertools import product
grid=[F(i,4) for i in range(5)]
total=0
for n,mu,eta,a,t,rho,h in product([F(1,10),F(1,6)],grid[1:],grid[1:],grid,grid,grid,grid):
    if rho+t>1: continue
    m=1-n
    r=(1-a)*h
    u=mu*m
    a0=eta*a+(1-eta)*(rho*a+t)
    y=a0+eta*n*r
    c2=mu*eta*m*n*r
    both=u*y-c2
    p,q=u-both,y-both
    assert min(both,p,q,1-u-y+both,p*q-c2)>=0
    d=eta+(1-eta)*rho
    ell=(1-eta)*(1-rho-t)
    z=1-u+(2*u-1)*ell
    k=(2*u-1)*d
    B=u+(1-2*u)*a0
    assert B==z+k*(1-a) and B>=min(u,1-u)
    assert p+q==B+eta*n*r
    assert 4*c2/(p+q)==4*mu*eta*m*n*(r/B)/(1+eta*n*r/B)
    total+=1
print(total,'rational channel and sector checks')
# log 5 = 2 atanh(2/3), positive series and geometric tail
x=F(2,3)
s=sum(2*x**(2*i+1)/(2*i+1) for i in range(30))
assert F(16094379,10**7)<s<s+2*x**61/(61*(1-x*x))<F(16094380,10**7)
print('vacuum coefficient at 80 percent lies in (1.6094379, 1.6094380)')
