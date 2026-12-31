from fractions import Fraction as F
from itertools import product
N=100000
k=15000
n=N-2*k
a=F(4,100)
g=F(89,100)
v=(1+F(2,10)/g)**2+F(36,100)/g**2
h=F(4,10)/g
bias=2*((1+a)*h)**2/k+(4*a*h/F(122)+ (1+3*a)*h*h/k)**2
bound=N*((2*v+v*v)/n+bias)
energy=8*F(22,7)*a*a/(1-3*a)
print('risk ceiling in thousandths',int(bound*1000)+1,'single lower',int(N*a*a))
print('energy ceiling in millionths',int(energy*10**6)+1)
assert 122**2<k and bound<16 and energy<F(46,1000)
for x,y,z in product((-a,a),repeat=3):
    table={(i,j):(1+i*x+j*y+i*j*z)/4 for i,j in product((-1,1),repeat=2)}
    assert min(table.values())>=F(22,100)
    assert sum(table.values())==1
    assert [sum(p*(i,j,i*j)[r] for (i,j),p in table.items()) for r in range(3)]==[x,y,z]
