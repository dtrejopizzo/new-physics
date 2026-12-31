from fractions import Fraction as F
from math import factorial
L=F(3,100)
r=L/100
c=F(5,8)
A2=1/(2*(L-4*r/3))
assert 16<A2<F(42,10)**2 and A2<(15000*r)**2
assert F(2,3)*(4*c)**3/15000>F(1,2000)
edge=4*A2*r*c**3/3
assert edge<F(41,1000)**2
assert (F(32,1000)+2*F(41,1000))/4+F(1,100)<F(4,100)
# normalized monitor slope
pi=F(22,7)
assert 2/L<F(82,10)**2
slope=F(82,10)*2*pi/L
assert slope<1720
assert F(2,3)*F(316,100)/pi>F(67,100)
overlap=F(67,100)-2*F(42,10)*1720*r*r-F(32,1000)-F(1,9999)
assert overlap>F(63,100)
z=F(63,10000)
m=50000
risk=(1+z)/(z*316)/sum((m*z*z)**j/factorial(j) for j in range(11))
assert risk<F(7,100)
print("squared edge mass upper millionths",int(edge*10**6)+1)
print("failure upper millionths",int(risk*10**6)+1)
# Exact trapezoid bin masses in units of A*step/8
step=L/400
w=[min(8,2*j+1,799-2*j) for j in range(400)]
def kernel(j):
    # 10*pi*step = 3*pi/4000
    scale=4000*10**9
    total=0
    for k in range(1,65):
        t=3*j*(3141592654 if k%2 else 3141592653)
        total+=((-1)**(k+1)*5*k*scale**2*10**9)//((k*scale)**2+t*t)
    return total
K=[kernel(j) for j in range(800)]
for sign in [1,-1]:
    a=w+[sign*x for x in w]
    raw=sum(x*y*K[abs(i-j)] for i,x in enumerate(a) for j,y in enumerate(a))
    value=raw*A2*(step/8)**2/10**9
    err=2*L*(F(5,65)+158*step+F(128,10**9))
    out=int(value*1000)
    assert err+F(1,1000)<F(1,100)
    print("relative sign, estimate in thousandths",sign,out)
def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
assert F(3141592653,10**9)<16*atan(5,10)-4*atan(239,11)
assert 16*atan(5,11)-4*atan(239,10)<F(3141592654,10**9)
