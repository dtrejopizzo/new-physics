from fractions import Fraction as F
from math import factorial
from itertools import product
q=F(9,10); c=F(8,9); e=F(1,4096)
T=8192
z=F(2)/(1-e)
dz=z*(15*F(22,7)+F(4,T))
assert 3*z<7 and 3*dz+F(7**3,2)<460
assert 16*F(985,970)/(3*F(T,800))**6<e**2
def tail(d,width):
 assert d>0
 x=200000*d*d/(width*width)
 return 1/sum(x**j/factorial(j) for j in range(40))
null=(q*c)**2/2
alt=(q*c)**2*(F(3,5)-8*e)
t=F('.351')
fa=tail(t-null,4)
miss=tail(alt-t,4)
disk=4*tail(F('.06'),8/q)
assert fa<F(1,100000) and miss+disk<F(1,1000)
print('null, alternative lower, threshold',null,alt,t)
print('false alarm and joint failure upper ppm',int(fa*10**6)+1,int((miss+disk)*10**6)+1)
for x,y in product((-1,0,1),repeat=2):
 assert sum((x+s*y) for s in (-1,1))==2*x
 assert sum(s*(x+s*y) for s in (-1,1))==2*y
print('control caps 7 and 460 in scaled units')
