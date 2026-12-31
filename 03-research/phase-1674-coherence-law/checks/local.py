from fractions import Fraction as F
from math import comb
R,H,g=F(9,100),F(3,5),F(17,20)
k=4000
n=50000-k
for m,i,q,T in [(400,110,229,10000),(500,126,253,10000),(1000,178,350,5000),(1000,178,352,2000),(2000,240,490,1000)]:
 L=n//m
 assert L*m==n
 t=F(i,10000)
 c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
 C,S=[F(1)],[F(0)]
 for _ in range(5):
  x,y=C[-1],S[-1]
  C.append(c*x-s*y)
  S.append(s*x+c*y)
 b=3*(S[5]+S[3])/8
 a=(3*C[5]+5*C[3])/8
 # round each coefficient out to 10^-20, then use a uniform error
 scale=10**20
 P=[0]*(L+1)
 for j in range(1,L+1,2):
  P[j]=int(scale*(-1)**(j//2)*comb(L,j)*(R*b)**j*a**(L-j))
 # bound curvature instead by uniform second derivative and linear interpolation
 Q=F(q,100)
 d=L*R*b
 second=2+4*Q*d+2*Q*Q*d*d*2+2*Q*d*d
 second+=F(1,62)/g*(2+2*Q*d+Q*d*d)
 assert (1/H-g*g)/k<F(1,62)**2
 grid=1000
 def risk(j):
  v=0
  den=1
  for z in reversed(P):
   v=v*j+z*den
   den*=grid
  p=F(v*grid,den*scale)
  return max(F(1,62)*F(j,grid)/g*abs(F(j,grid)-Q*h)+(F(j,grid)-Q*h)**2+Q*Q*(1-h*h)/m for h in (p,p*(1-F(L-1,T))))
 X=max(risk(j) for j in range(grid+1))+second/(8*grid**2)+90*L*F(1,scale)
 h=5*t
 Y=(H+2*h*h)/(n*R*R*(H-2*h*h)**2)
 gain=2*(1/H-g*g)/k
 U=(X+Y+gain)/g**2
 print(m,i,q,T,-(-X*10**6//1),-(-U*10**6//1),int((1-U/F(2,75))*10**6))
 if m==1000 and T==5000: assert U<F(2,75)
