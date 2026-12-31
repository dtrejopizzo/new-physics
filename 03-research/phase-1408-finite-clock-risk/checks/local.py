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
def root(x):
 return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
def up(x):return -(-x.numerator*10**9//x.denominator)
lo,hi=weights(F(89,100)),weights(F(91,100))
Q,R,V=moments(lo[0],lo[1],hi[2])
_,L,_=moments(hi[0],hi[1],lo[2])
H=F(91,100)/(1-F(91,100)**3)
G=1+2*H
assert l<m and R<1 and V<1
N=50
for p in (1,2,3,5,10):
 f=F(p,100)
 t=a*f*b*R
 assert t<1
 # error in conditional means, relative to deterministic targets
 dx=a*f*root(b*G*R)+a*a*root((b*V)**2+b*G*V)/2+4*e
 dy=v*f*root(b*G*R)
 # X conditional variance: ideal sine plus perturbations
 vx=(1-W)/2+a*a*b*V+(1-U*U)*(a*a*b*V+t*t+(a*f)**2*b*G*R)+10*e
 # Y kick fluctuation and alternating drift
 vy=b*V+2*k2*H*M*a*a*b*V+(v*f)**2*((b*R)**2+b*G*R)*(a*a/2)**2*(D-1)**2*M
 for name,noise,delta,cap,lower,scale in [
 ('X',vx,dx,t,s*U*a*b*L*f*(1-t*t/6),F(7,2)),
 ('Y',vy,dy,v*f*b*R,s*v*f*b*L*(1-M*a*a/2),F(345))]:
  bias=max(abs(cap-scale*f),abs(lower-scale*f))+(a*a*b*(V+f*f*G*R)/2+4*e if name=='X' else 0)
  risk=(noise+3*delta**2+(1-s)*(cap+delta)**2)/N/scale**2+(bias/scale)**2
  print(p,name,up(bias/scale),up(risk),int(10**9/(101000*Q/(1-f*f)+10/f**2)))
