from fractions import Fraction as F
from math import factorial
pi=F(22,7)
d=256
delta=F(1,1024)
w=delta/(8*d)
rho=pi*pi/(12*64)
tail=((pi/w+pi*d/delta+F(3,2))/900000000)**2
A=F(16,25)*F(3,4)*(1-(pi/4)**2/6)*(1-2*rho)
floor=A*A*(1-(64*delta*14)**2/2)*F(9,10)*(1-F(1,50))**2
n=30000
t=F(24,1000)
radius=F(3,2)*t+4*tail
threshold=F(57,1000)
angle=F(7,10)
assert floor-radius>threshold
assert radius<threshold*(angle-angle**3/6)
assert angle/64<F(3,256) and 3*angle<3
x=n*t*t/2
failure=28/sum(x**j/factorial(j) for j in range(32))
assert failure<F(1,200)
assert 3*n<=100000
for key,val in [('floor',floor),('radius',radius),('failure',failure)]:
    print(key,int(val*10**6),'ppm floored')
print('shots',2*n,'uses',3*n,'radians',angle/64)
