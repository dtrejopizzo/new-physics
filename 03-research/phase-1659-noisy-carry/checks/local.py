from fractions import Fraction as F
N=50000
R=F(17,100)
pi2=F(22,7)**2
L=4/(F(22,19)*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
from math import prod
for C,width,loss in [(990,10,1),(995,5,1),(999,5,1)]:
 for blocks in (2,4,5,8,10,16,20):
  k=N//blocks
  for rate in (0,1,3,5,10,20,50,100):
   t=F(1,2)-F(width,10000)
   T=1-t
   a=F(C,1000)**2
   e=F(loss,750)
   lo=a*((1-e)*(8*t-4*t*t)/5+e*4*t/5)+(1-a)*t
   hi=(8*T-4*T*T)/5
   m=(9+16*T-8*T*T)/25+e*F(17,100)
   best=None
   for n in range(6000,100001,2000):
    s=F(n*n,100*(2*n-1))
    D=F(25*(k-1)*rate,10**10)
    v=F(100,2*n-1)
    w=F(30000,(2*n-1)*(2*n-3))-F(100,2*n+2)**2+4*v*D+2*D**2
    def cf(j):
     return prod(F(n-i,n+i+1) for i in range(j))
    def low(j):
     return cf(j)*(1-F(j*j,50)*D/2)
    b=t*T*low(10)+4*t*low(8)/5-F(1,4)*cf(2)/5
    l=a*((1-e)*b+e*4*t*low(8)/5)+(1-a)*t*low(10)
    h=F(1,4)*cf(10)+4*T*cf(8)/5-t*T*low(2)/5
    assert b>t*low(10) and b>4*t*low(8)/5 and h>T and h>4*T/5
    g=(lo+hi)/2
    f=(l+h)/2
    X=m+blocks*s/N+R**2*max(0,N*(g-lo)**2-lo**2)
    Y=m+(v+D/2)/8+R**2*max(0,N*((f-l)**2+F(103,100)**2*w/blocks)-l**2)
    U=X/g**2+Y/f**2+8*N*R**2*F(1,10**16)
    best=min(best or (U,n),(U,n))
   U,n=best
   print(C,width,blocks,rate,n,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6//1))
