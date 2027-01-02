from fractions import Fraction as F
for d in range(2,9):
 f=[(17*i+3)%29 for i in range(2**d)]
 edge=sum((x-f[i^(1<<j)])**2 for i,x in enumerate(f) for j in range(d))
 coeff=[sum((-1)**bin(i&s).count('1')*v for i,v in enumerate(f)) for s in range(2**d)]
 assert edge*2**d==4*sum(bin(s).count('1')*v*v for s,v in enumerate(coeff))
 for h in range(d//2+1):
  assert 2*h*(d-h)<=4*h*(d-1)
for i in range(1,50):
 s=F(i,100)
 for b in range(1,21):
  assert (s/(s+1)<=2*s/(4*s+1+F(1,b)))==(2*s+F(1,b)<=1)
print('7 sign cubes and 980 depth comparisons verified')
