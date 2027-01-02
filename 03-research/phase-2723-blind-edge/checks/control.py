from fractions import Fraction as F
N=100000
a=F(3,20)
e=F(1,100000)
d=F(1,1000)
alpha=F(1,25)
v=F(2,3)+17*d
s=e/(F(1,2)-e)
H=(F(1,2)+e)*(1+s)/((1-s)*(1-2*a*a))
low=4/(H+20/(N*a*a))
high=4*(v+alpha+(v+16*d*d/alpha+3/(alpha*alpha*N))/(1-1/(alpha*N)))+N*(20*e)**2
print(high,low,1-high/low)
assert high<F(572,100) and low>F(15,2)
