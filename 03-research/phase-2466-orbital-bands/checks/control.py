from fractions import Fraction as F
for j in range(6,4001):
 t=F(j,4)
 bins=[k for k in range(2,14) if 2**k<=2*t+1 and 2**(k+1)>t-1]
 assert len(bins)<=4
for m in range(2,32):
 for k in range(1,m+1):
  assert F(1,m*m)<=F(1,m*k)
for i in range(1,50):
 z=F(i,50)
 assert z**8<=z**7 and z**16<=z**10
for i in range(1,8):
 for j in range(1,8):
  u,v,w=i+2*j,3*i-j,i-j
  X=[[0,u,v],[-u,0,w],[-v,-w,0]]
  a=[i,j,1]
  y=[j,-i,2]
  assert sum((y[k]*a[l]-a[k]*y[l])*X[k][l] for k in range(3) for l in range(k+1,3))==sum(y[k]*X[k][l]*a[l] for k in range(3) for l in range(3))
print('3995 bin checks, 495 rank comparisons and 49 power and 49 wedge checks')
