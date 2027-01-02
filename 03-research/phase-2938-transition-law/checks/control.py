from fractions import Fraction as F
from itertools import product
I=range(3)
q=F(1,3)
for g,s in product(I,(-1,1)):
 for i in I:
  x=y=F(0)
  for b in (-1,1):
   j=(g-b*s)%3
   x+=F(1-2*(j==i),2)
   y+=F(b*((i-j+1)%3-1),3)
  assert x==(i==g) and y==s*((i==g)-q)
P=[[q+F(a*b,6) for b in (1,1,-2)] for a in (1,-1,0)]
assert all(min(row)>=0 and sum(row)==1 for row in P)
for i,j in product(I,repeat=2):
 assert sum(P[i][k]*P[k][j] for k in I)==q
assert sum(P[i][i] for i in I)==1
assert max(sum(abs(v-q) for v in row) for row in P)==2*q
assert sum((v-q)**2 for row in P for v in row)==q
a=F(1,32)
assert 2*(8*a+q+a)/(q-a)<=8
assert 3*81/(q-a)<1024
assert 32**2/(1-F('.12')**2)<2048
assert F(1,2)*16*3*F(8,9)<22
print('signed decoder: all six input cases exact')
print('P^2 uniform; repeat 1/3; row discrepancy 2/3; squared Frobenius contrast 1/3')
print('filter and moment constants OK')
