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
M0=M-e*(D-1)**2
M4=F(sum(t*t*(D-1-2*i)**4 for i,t in enumerate(c)),Z)+e*(D-1)**4
lo,hi=weights(F(89,100)),weights(F(91,100))
assert m>l>0 and 1-a*a*(D-1)**2/2>F(3,4)
assert lo[2]*(m+3*l)*F(3,16)>lo[1]*3*(m-l)/4
def limits(K):
 return 1-K*a*a*M/2,1-K*a*a*(M0-e*(D-1)**2)/2+K*K*a**4*M4/24
def cell(t):
 P,A,_=weights(t)
 p,g,B=weights(t+F(1,10000))
 _,R,V=moments(P,A,B)
 _,L,_=moments(p,g,weights(t)[2])
 lower=s*b*v*(p*limits(1)[0]+(L-p)*limits(k2)[0])
 upper=b*v*(P*limits(1)[1]+(R-P)*limits(k2)[1])
 H=(t+F(1,10000))/(1-(t+F(1,10000))**3)
 drift=A*(3*l*l/2)**2+B*(((3*l+m)**2-k2)/8)**2+A*(3*((m-l)**2-k2)/8)**2
 noise=b*(V+2*H*v*v*M*a*a*drift)
 mix=(v*b*R)**2*(1-s+a**4*M4/4)
 return lower,upper,noise,mix
rows=[cell(F(i,10000)) for i in range(8900,9100)]
def risk(c):
 return max((noise/50+(mix/50+max(abs(c-L),abs(c-U))**2)/100)/c**2 for L,U,noise,mix in rows)
for j in range(340,351):
 print(j,-(-risk(j)*10**9//1))
P,A,B=hi
Q=P+(B+3*A)/4
f=F(1,10)
floor=1/(101000*Q/(1-f*f)+12/f**2)
x=F(69492,10**9)
assert max(x,risk(345))<F(70044,10**9)
assert x+risk(345)<2*floor
print('trace upper',-(-(x+risk(345))*10**9//1),'lower',2*floor*10**9//1)
