from fractions import Fraction as F
d=F(4,5)
x=3*d/4
p=(2+d)/3
z=(1+d*d/(2*x))/2
slope=d*(p-d)
penalty=d*(p*(1-d)+(1-p)*d)+x*x*2*z*(1-z)
t=F(13,100)
e=F(1,10000)
base=d+x*x
saving=(1-e)*(base+t*slope-t*t*penalty/(1-t))
print('base slope penalty',base,slope,penalty)
print('upper fraction',1-saving/2)
assert 1-saving/2<F(417,1000)
