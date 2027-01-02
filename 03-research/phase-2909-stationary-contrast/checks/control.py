from fractions import Fraction as F
from itertools import product
def mm(A,B):
 return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
n=0
for u,v,b,x,y in product((F(1,3),F(1,2)),(F(1,2),F(2,3)),(F(-1,8),0,F(1,8)),(-1,0,1),(-1,0,1)):
 A=[[u,b],[b,v]]
 H=[[x,y],[y,-x]]
 S=mm(A,H)
 assert tr(mm(S,S))==tr(S)**2+2*(u*v-b*b)*(x*x+y*y)
 n+=1
assert F(1,2)>(F(1,2)+F(3,32))**2
assert 32*4**2*F(65,6)*9**2<500000
print('real traceless Gram checks',n)
print('nine-test risk coefficient below 500000')
