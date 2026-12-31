from fractions import Fraction as F
N=50000
R=F(17,100)
pi2=F(22,7)**2
L=4/(F(22,19)*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
for C,width in [(990,10),(995,5),(999,5)]:
 for blocks in (1,2,4,5,10):
  for loss in (0,1,2,5,10):
   t=F(1,2)-F(width,10000)
   T=1-t
   a=F(C,1000)**2
   e=F(loss,750)
   lo=a*((1-e)*(8*t-4*t*t)/5+e*4*t/5)+(1-a)*t
   hi=(8*T-4*T*T)/5
   m=(9+16*T-8*T*T)/25+e*F(17,100)
   best=None
   for n in range(10000,140001,2000):
    s=F(n*n,100*(2*n-1))
    v=F(100,2*n-1)
    w=F(30000,(2*n-1)*(2*n-3))-F(100,2*n+2)**2
    g=(lo+hi)/2
    z=(hi-lo)/2
    X=m+blocks*s/N+R**2*max(0,N*z*z-lo**2)
    Y=m+v/8+R**2*max(0,N*((z+2*v)**2+4*w/blocks)-(lo-2*v)**2)
    U=(X+Y)/g**2+8*N*R**2*F(1,10**16)
    best=min(best or (U,n),(U,n))
   U,n=best
   print(C,width,blocks,loss,n,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6//1))
