from fractions import Fraction as F
from math import factorial,isqrt
H=F(3,5)
e=sum(F(1,factorial(i)) for i in range(16))
def up(x):
 return F(isqrt(int(x*10**24))+1,10**12)
def trig(u):
 return (1-u*u)/(1+u*u),2*u/(1+u*u)
A=F(26**2,240)
B=F(24**2,240)
p=F(2*26*24,240)/(1+A+B)
R=4*A*p*p/(1+B)**2/(1+4*(A-F(26*24,240)*p)/(1+B))
assert R>1/e
print('weak',R,int(H*(1+R)*10**6))
for j in (1,2,3,4,5,8,10):
 w=F(j,1000)
 r,m=trig(13*w)
 f,g=trig(12*w)
 x,y=trig(w)
 C,S=[F(1)],[F(0)]
 for _ in range(10):
  C.append(C[-1]*x-S[-1]*y)
  S.append(S[-1]*x+C[-2]*y)
 c=(3*C[10]+5*C[6])/8
 b=3*(S[10]+S[6])/8
 p=m*g/(1-r*c*f)
 a=c*f
 K=m*c*(m*f-r*c*p*g)
 h=C[10]/4+2*C[8]/5-C[2]/20
 Y=h*h/(H+F(72,625)*S[3]**2)
 assert 0<a<1 and 0<p<1 and K>=0 and 0<m<1
 for N in (50000,1000000):
  slope=m*b*p/(1-a)*(1-F(1,N)/(1-a))
  assert slope>0
  X=slope**2/(1+2*K/(1-a))
  U=H+(up(H/e)+8*up(F(1,N)))**2
  print(j,N,int(X*10**6),int(Y*10**6),int((X+Y)*10**6),-(-U*10**6//1))
  if j==2 and N==1000000: assert X+Y>U
# Two equal segments, one intermediate instrument.
def ratio(u):return (1-u*u)/(1+u*u),2*u/(1+u*u)
r,m=ratio(F(72,100))
f,g=ratio(F(76,100))
w=F(43,100)
for L in (25000,50000,500000,1000000,0):
 t=F(1,L) if L else F(0)
 z2=2*w*t/H
 # (1-w/L)^L >= exp(-w-w^2/(L-w))
 x=w+w*w*t/(1-w*t)
 low=sum((-x)**j/factorial(j) for j in range(14))
 y=w-w*w*t/(6*H*H)
 high=sum((-y)**j/factorial(j) for j in range(15))
 K=high*m*f-low*low*r*g
 d=low*f+r*low*f+m*g
 X=2*w/H*(H-z2/6)**2*low**2*(m+d)**2/(4*(1+K))
 Y=(H-2*z2/4)**2/(H+2*z2/4)
 U=H+(up(H/e)+8*up(t))**2
 print('split',L,int(X*10**6),int(Y*10**6),int((X+Y)*10**6),-(-U*10**6//1))
 if L in (0,1000000):assert X+Y>U
