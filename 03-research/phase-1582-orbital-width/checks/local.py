from fractions import Fraction as F
from itertools import product
r,R=F(1414213,10**6),F(1414214,10**6)
assert r*r<2<R*R
l=F(4,5)
e=F(1,1000)
assert F(95,100)**4>l
v=F(8**2*2,4*25000)
assert v==F(4**2*4,4*12500)==F(128,100000)
w=F(35778,10**6)
assert w*w>v
risk=((2*w+(16+8*R)*e)/l)**2
assert risk<F(154,10000) and 4*v/l**2==F(8,1000)
print('risk upper',risk)
for t in [1,r,R]:
 d=(32+16*t)*e/(l+32*e)
 print('diameter endpoint',t,d,'quarter square',d*d/4)
n=0
for i,j,k in product(range(-10,11),repeat=3):
 s,x,y=F(i,10),F(j,10),F(k,10)
 a,b,c=(1+s+x)/2,y/2,(1+s-x)/2
 assert (0<=a<=1 and 0<=c<=1 and a*c>=b*b and (1-a)*(1-c)>=b*b)==(x*x+y*y<=(1-abs(s))**2)
 n+=1
print('grid',n)
