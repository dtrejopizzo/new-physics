from fractions import Fraction as F
from math import factorial
d=256
delta=F(1,1024)
pi=F(22,7)
w=delta/(8*d)
rho=pi*pi/(12*64)
# use a bounded offset plus the rms reference/jitter on the remaining window
tail=((pi/w+pi*d/delta+F(3,2))/900000000)**2
A=F(16,25)*F(3,4)*(1-(pi/4)**2/6)*(1-2*rho)
floor=A*A*(1-(64*delta*14)**2/2)
t=F(1,25)
radius=F(3,2)*t+4*tail
angle=F(3,5)
assert radius < floor*(angle-angle**3/6)
assert 3*angle<3 and angle/64 < F(3,256)
n=14000
x=n*t*t/2
failure=28/sum(x**j/factorial(j) for j in range(25))
assert failure<F(1,100)
for key,val in [('tail',tail),('contrast',floor),('radius',radius),('failure',failure)]:
    print(key,int(val*10**6),'ppm floored')
print('attempts',2*n,'radians',angle/64)
assert floor>F(1086,10000) and radius<F(603,10000)
assert failure<F(4,10000)
