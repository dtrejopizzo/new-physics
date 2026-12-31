from fractions import Fraction as F
from math import comb
e,R=F('.955'),F('.35')
l=F('.501702')
N=1414
s=52
b=F('-.0814')
c=F('.46')
L=F('1.013')
assert (L-1)*(L-c)>b*b and c>b*b
v=F('.705902')
V=F('.705903')
assert v*v<1-l<V*V
def cost(x,y,z):
    T=x*x+2*y*y+z*z
    A=x*z+y*y
    B=y*(x+z)
    # variance = eta*(T+2*r*B) - eta^2*(T/2+r^2*A+2*r*B)
    lin=T+2*v*B
    quad=T/2+v*v*A+2*V*B
    assert quad>0
    return hi*lin-lo**2*quad+F('2e-10')*2*T
t=L**2/s
tail=t**2/2/(1-t/3)
# cos, sin variances via powers
even=F(1,2)*(1+(2+c)*b*b)**2/s**2+L**2*t**4/24/(1-t/5)
odd=L**2*t/(1-t/2)
U,H=F('.995'),F('.95')
den=4*N*(e*l)**2
z=4*F('.004')**3+12*F('1e-8')
charge=F('.49')*(8*comb(11,6)*(N*F('1e-5'))**6+4*N*176*z*z)
charge+=F('.49')*F('1.02e-6')+F('2.8e-7')/1300
def bound(q):
    a=lo/e
    h=hi/e
    p=F('.9')*lo*(1-q)
    var=H**2*p*(1-p)/(4000*(F('.9')*e)**2)
    W=U+H*(1-a*(1-q))
    A=W**2+var
    assert A<1
    g=lambda x:x*(U+H*(1-x))
    low=min(g(a*(1-q)),g(h))
    high=(g(a)+abs(U+H-2*H*a)*(h-a+q*h))/(1-q)
    bias=max(1-low,high-1)**2
    u=cost(1,b,c)
    w=cost(1+b*b,b*(1+c),c*c+b*b)
    price=A*(2*u+w/s+2*L**2*tail+(s+F(N,400))/N+F('1.26')*q)/den
    return charge+price+R**2*(bias+h*h*(var+A*(odd/N+even)/2))
for Q in [0,5,7,8,10]:
    worst=0
    for j in range(450):
        lo=e+F(j,10000)
        hi=lo+F(1,10000)
        worst=max(worst,bound(F(Q,10000)))
    if Q<=8: assert worst<F(".000657")
    print(Q,-(-worst*10**12//1))
