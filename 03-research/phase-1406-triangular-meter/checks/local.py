from fractions import Fraction as F
from math import isqrt
J,q,H,k2=F(32413,181600),F(211,1600),F(900,271),F(34384,51529)
s,v,e=F(199,200),F(49,50),F(1,10000)
for D in (16,32,64):
 c=[min(i+1,D-i) for i in range(D)]
 Z=sum(t*t for t in c)
 M=F(sum(t*t*(D-1-2*i)**2 for i,t in enumerate(c)),Z)+e*(D-1)**2
 best=[]
 for b in (1000,1250,2000,2500,4000,5000):
  z=1-F(b,500000)
  A,B=[sum(c[i]*c[i+h]*z**(bin(i^(i+h)).count("1")) for i in range(D-h))/Z for h in (1,2)]
  for j in range(40,201):
   a=F(1,j)
   u=a*a*b*J
   x=1-a*a*(F(1,3)+b*J+2*H)
   slope=A*a*b*J*x-4*e*(isqrt(b)+1)
   if u>=F(1,2) or min(slope,1-M*a*a/2)<=0:continue
   X=s*slope**2/(b*q*((1-B)/2+B*u+2*e))
   Y=s*J/q*v*v*(1-M*a*a/2)**2/(1+2*k2*H*M*a*a)
   best.append((min(X,Y)*b/(b+20),b,j,X,Y))
 R,b,j,X,Y=max(best)
 print(D,b,j,*(int(t*10**6) for t in (X,Y,R)))
