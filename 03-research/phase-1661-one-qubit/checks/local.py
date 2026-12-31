from fractions import Fraction as F
N=50000
R=F(17,100)
pi2=F(22,7)**2
for direct in (False,True):
 J=F(1) if direct else F(2,3)
 L=4/(J*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
 for c in (10000,9999,9990,9950,9900,9800,9500):
  for vis in (1000,999,995,990,980,950,900):
   a=F(c,10000)**2
   v=F(vis,1000)
   f=F(1) if direct else F(1,2)-a/4
   j=F(1) if direct else F(1,2)+a/6
   H=j+f*f*F(1,3)
   g=H-(1-v)*(f/2+f*f/6)
   B=j*j/2+f*f*F(7,18)
   U=2*(2*H+2*R*R*max(0,B-g*g))/g**2+8*N*R**2*F(1,10**16)
   if direct and c!=10000:continue
   print(int(direct),c,vis,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6//1))
for c in (10000,9950,9900,9800,9500):
 a=F(c,10000)**2
 f=F(1,2)-a/4
 lo=F(1,2)+a/6+F(2,3)*f*f/(1+f)-F(1,N)
 hi=F(7,10)
 g=(lo+hi)/2
 variance=F(1,4)*F(5,3)**2
 U=4*(hi+2*R**2*((variance-lo**2)/4+N*(hi-g)**2/4))/g**2+8*N*R**2*F(1,10**16)
 L=4/(F(2,3)*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
 print('greedy',c,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6))
