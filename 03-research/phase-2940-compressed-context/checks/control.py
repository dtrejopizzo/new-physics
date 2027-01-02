from fractions import Fraction as F
from math import factorial
from itertools import product
def el(x):
 return sum(F(x)**j/factorial(j) for j in range(100))
for k in range(1,7):
 for pattern in product((-1,1),repeat=k):
  assert sum(initial*pattern[0] for initial in (-1,1))==0
  for initial in (-1,1):
   out=[initial]
   for s in pattern:out.append(out[-1]*s)
   assert tuple(a*b for a,b in zip(out,out[1:]))==pattern
  assert sum(F(1,2) for initial in (-1,1) if initial*pattern[0]==1)==F(1,2)
R=F('.12')
eps=580000/el(20)+F(1,10**8)
for nr,nt,cost in [(11248,25000,2),(22496,50000,1)]:
 assert nr%4==nt%4==0 and (nr+nt)*cost+(cost==1)<=72500
 def up(n):
  i=1
  while i*i*n<4*10**12:i+=1
  return F(i,10**6)
 risk=((up(nt)+3*R*up(nr))/(F('.225')*(1-F('.15')**2/8)))**2+4*R**2*eps
 print(nr,nt,'risk ceiling ppm',int(risk*10**6)+1)
 assert risk<R**2
assert F(14,2048)<F('.007')
assert F(100000,2**24)<F('.006')
