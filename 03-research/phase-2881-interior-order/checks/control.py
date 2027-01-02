from fractions import Fraction as F
from math import comb
# Full vertex polynomial test on a relaxed rectangle.
# P=T*b*e-s*r*(t*t*e+(1-t)**2*b), t=.8-2h/s.
# Need P*( (T-s)*s*b*e - h*(x-z)^2*(b+e)) >= h*s*r*(x-z)^2*(t*e-(1-t)*b)^2
# replace (x-z)^2 by s^2 and divide second diagonal by s.
a=F(4,5)
def values(s,u):
 w=(1-a-s)*u/4
 h=s*w
 b=a*a-h;e=(1-a)**2-h;T=1-b-e;t=a-2*w
 P=T*b*e-s*(1-s)*(t*t*e+(1-t)**2*b)
 R=(T-s)*b*e-h*s*(b+e)
 return P,R,P*R-h*(1-s)*s*s*(t*e-(1-t)*b)**2
# interpolate tensor Bernstein coefficients via exact Gaussian elimination
N=12
nodes=[F(i,N) for i in range(N+1)]
def transform(rows):
 m=[[comb(N,j)*x**j*(1-x)**(N-j) for j in range(N+1)]+list(row) for x,row in zip(nodes,rows)]
 for i in range(N+1):
  p=m[i][i]
  m[i]=[x/p for x in m[i]]
  for j in range(N+1):
   if j!=i:
    f=m[j][i]
    m[j]=[x-f*y for x,y in zip(m[j],m[i])]
 return [row[N+1:] for row in m]
for k in range(3):
 grid=[[values(x/5,u)[k] for u in nodes] for x in nodes]
 co=transform(list(zip(*transform(grid))))
 print(k,min(map(min,co)),sum(c<0 for row in co for c in row))
 assert min(map(min,co))>=0
