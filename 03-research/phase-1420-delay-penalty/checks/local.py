from fractions import Fraction as F
def b(x):return (x*x-3*x/4+F(1,4))/4
def c(x):return x*(1-3*x/4+x*x/4)/4
def cell(i):
 x,y=F(i,10000),F(i+1,10000)
 return c(x),b(x)-c(y)*y**3*F(16,25),x**3/4-b(y)*c(y)
C,B,J=map(min,zip(*(cell(i) for i in range(8900,9100))))
print('lower billionths',*(int(10**9*t) for t in (C,B,J)))
for D in (0,1,2,5,12,25):
 delta=4*C*B*(J*F(64,25))**D
 gap=delta**2/(16*(D+2))
 print(D, int(gap*10**50))
from itertools import product
lo,hi=F(89,100),F(91,100)
for t,u,v,x,h in product((lo,hi),(b(lo),b(hi)),(c(lo),c(hi)),(-F(4,5),F(4,5)),(-1,1)):
 den=F(1,2)-h*v*x
 num=h*u-t**3*x/2
 assert den>0 and abs(num)<=F(4,5)*den
assert min(B,C,J)>0 and J*F(64,25)<1
print('posterior cone OK')
