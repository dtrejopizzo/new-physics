from fractions import Fraction as F
from math import factorial
def logbounds(x):
    z=F(x-1,x+1)
    lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(25))
    return lo,lo+2*z**51/(51*(1-z*z))
l2,u2=logbounds(2)
l3,u3=logbounds(3)
cross=(176*u2-108*l3)/(8*F(31415,10000))
assert cross<F(134,1000)
assert 12<F(35,10)**2 and 42**2+23**2<62**2
assert 12*9+(2*F(22,7)*F(21,20))**2<13**2
for n in (100,85):
    t=F(1,n)
    E=1/sum((n*F(1,20))**j/factorial(j) for j in range(40))
    s=12*t*t*E+576*t**3*E
    b=F(88,7)*t*t/F(244,100)
    a=F(185,1000)-b
    c=F(134,1000)+b
    eta=F(4,5)
    j=eta**2*(F(1111,10000)*c+4*s)
    h=2*eta*s
    both=eta**2*(a*a-c*c)
    single=eta*(1-eta)*a
    none=(1-eta)**2
    assert a>c and both>0
    info=j*j/both+2*(j+h)**2/single+(j+2*h)**2/none
    assert info<F(19,1000)
    print(n,'information upper ppm',int(info*10**6)+1,'double probability floor ppm',int(both*10**6))
