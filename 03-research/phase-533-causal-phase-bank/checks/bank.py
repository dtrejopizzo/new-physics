from fractions import Fraction as F
from math import factorial
pi=F(22,7)
d=256
N=d*d
M=24*N
a=4*N
degree=6*(a-1)
assert degree<M and F(24*7,16)>10
leak=2*F(3,10)**12*(1+F(10,11))
assert leak<F(3,10**6)
# Aggregate tolerances after removing common delay and known carrier phases.
err=2*leak+F(1,50000)
bias=6*err
delta=F(1,1024)
w=delta/(8*d)
rho=pi*pi/(12*64)
tail=((pi/w+pi*d/delta+F(3,2))/900000000)**2
A=F(16,25)*F(3,4)*(1-(pi/4)**2/6)*(1-2*rho)
floor=A*A*(1-(64*delta*14)**2/2)*F(9,10)*(1-F(1,50))**2
n=30000
t=F(24,1000)
radius=F(3,2)*t+4*tail+bias
threshold=F(57,1000)
angle=F(7,10)
assert floor-radius>threshold
assert radius<threshold*(angle-angle**3/6)
assert angle/64<F(3,256) and 3*angle<3
x=n*t*t/2
failure=28/sum(x**j/factorial(j) for j in range(32))
assert failure<F(1,200) and 3*n<=100000
print('grid degree stages',M,degree,2*degree)
print('max nominal offset two banks',int(2*degree*8*pi)+1)
print('max unit exposures',3*n*(d-1))
for key,val in [('leak',leak),('err',err),('bias',bias),('radius',radius),('floor',floor)]:
    print(key,int(val*10**9),'ppb floored')
