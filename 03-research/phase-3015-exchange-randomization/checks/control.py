from fractions import Fraction as F
from math import isqrt
# Conjugation signs for active Pauli X,Y,Z by I,X,Y,Z.
signs=[[1 if i==0 or i==j else -1 for j in (1,2,3)] for i in range(4)]
assert [sum(c) for c in zip(*signs)]==[0]*3
B=sum(4*(F(isqrt(min(t,500-t)*10**8)+1,10000)+2)**2
      for t in range(2,501))
n=499
dc,dr=F(1,10**13),F(4,10**12)
a,b=F(1,10000),F(1,10**9)
parts=dict(nominal=F(1441,10**6)-(F(22,7)/502)**2+F(164060204,10**12),
           ideal_folds=6*(n*dc+B*dr),fourier=2*511**2*(dc+dr),
           frame_diffusion=2*n*3*4040*dc,averaged=4*n*a*a,residual=4*n*b)
for name,x in parts.items():
    print(name,x*10**12//1+1)
risk=sum(parts.values())
print("upper risk in 1e-12 units",risk*10**12//1+1)
assert risk<F(1604,10**6)
