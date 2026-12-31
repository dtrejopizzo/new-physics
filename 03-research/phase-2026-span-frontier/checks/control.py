from fractions import Fraction as F
from itertools import product
def tv(b,x,y):
    s=x+y
    return (abs((1-b)*s)+abs(x-b*s)+abs(y-b*s)+abs(b*s))/2
n=0
for i,j,k in product(range(11),range(-10,11),range(-10,11)):
    b,x,y=F(i,20),F(j,10),F(k,10)
    assert tv(b,x,y)==max(abs(x),abs(y),(1-b)*abs(x+y))
    n+=1
print('signed table controls',n)
b0,b1=F(28,1000),F(536,10000)
assert F(8,100)*16/F(22,7)**3*F(25,36)>b0
d0,d1=F(19,1000),F(192,10000)
p0,p1=4*F(72,100)*F(8,10)*F(106,10000),4*F(72,100)*F(8,10)*F(11,1000)
def f(s):
    return max(1,(1-b0)*(1+F(12,5)*s))
def g(s):
    return 1+F(6)*s
assert f(F(12,1000))==1
assert d1*f(F(12,100))<p0
assert d1*g(F(45,1000))<p0
assert (1-b1)*2*F(71,100)*d0>p1
print('count plateau through 0.012')
print('count upper at .12',d1*f(F(12,100)),'coherent upper at .045',d1*g(F(45,1000)))
print('partner range',p0,p1,'count lower at .71',(1-b1)*2*F(71,100)*d0)
