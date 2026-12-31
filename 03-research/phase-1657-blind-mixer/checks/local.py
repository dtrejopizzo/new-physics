from fractions import Fraction as F
N=50000
R=F(17,100)
pi2=F(22,7)**2
L=4/(F(22,19)*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
for amin in (980,990,995,999):
 for width in (0,5,10,15,20,30,40):
  t=F(1,2)-F(width,10000)
  T=1-t
  a=F(amin,1000)**2
  lo=a*(8*t-4*t*t)/5+(1-a)*t
  hi=(8*T-4*T*T)/5
  m=(9+16*T-8*T*T)/25
  best=None
  for s in range(250,801,10):
   v=F(1,4*s)
   g=(lo+hi)/2
   z=(hi-lo)/2
   X=m+F(s,N)+R**2*max(0,N*z*z-lo**2)
   Y=m+v/8+R**2*max(0,N*((z+2*v)**2+8*v*v)-(lo-2*v)**2)
   U=(X+Y)/g**2+8*N*R**2*F(1,10**16)
   best=min(best or (U,s),(U,s))
  U,s=best
  print(amin,width,s,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6//1))
