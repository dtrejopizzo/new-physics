from fractions import Fraction as F
from math import isqrt
J,q,H,k2=F(32413,181600),F(211,1600),F(900,271),F(34384,51529)
s,v,e=F(199,200),F(49,50),F(1,10000)
for D in (64,):
 c=[min(i+1,D-i) for i in range(D)]
 Z=sum(t*t for t in c)
 M=F(sum(t*t*(D-1-2*i)**2 for i,t in enumerate(c)),Z)+e*(D-1)**2
b,a=2000,F(1,98)
z=1-F(b,500000)
U,W=[sum(c[i]*c[i+h]*z**bin(i^(i+h)).count("1") for i in range(D-h))/Z for h in (1,2)]
def weights(t):
 return ((1-t)**2/8,(1-t*t)/8,(1+t)**2/8)
t=F(9,10)
P,A,B=weights(t)
C=(B+3*A)/4
d=(B-A)/4
T=2*A+B-3*d*d/(2*C)
l=d/T
m=1-3*d*l/(2*C)
assert 3*l*l+m*m==k2
def moments(P,A,B):
 C=(B+3*A)/4
 d=(B-A)/4
 return P+C,P+3*d*l+C*m,P+(3*l*l*(A+(3*B+A)/4)+6*d*l*m+C*m*m+C*k2)/2
assert moments(P,A,B)==(q,J,J)
def cell(t,h):
 lo,hi=weights(t-h),weights(t+h)
 Q,_,V=moments(lo[0],lo[1],hi[2])
 _,R,_=moments(hi[0],hi[1],lo[2])
 H=(t+h)/(1-(t+h)**3)
 slope=U*a*b*(R-a*a*V*(F(1,3)+b*V+2*H))-4*e*45
 assert slope>0 and a*a*b*V<F(1,2) and 1-M*a*a/2>0
 X=s*slope**2/(b*Q*((1-W)/2+W*a*a*b*V+2*e))
 Y=s*v*v*R**2*(1-M*a*a/2)**2/(Q*V*(1+2*k2*H*M*a*a))
 return tuple(int(i*b/(b+20)*10**6) for i in (X,Y))
for w in (0,1,2,5,10,20,30,40):
 rows=[cell(t+F(i,10000),F(1,10000)) for i in range(-10*w,10*w+1)]
 print(w,*cell(t,F(w,1000)),*map(min,zip(*rows)))
