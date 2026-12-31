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
    return lo*lin-lo**2*quad+(hi-lo)*max(0,lin-2*lo*quad)+F('2e-10')*2*T
t=L**2/s
tail=t**2/2/(1-t/3)
# cos, sin variances via powers
even=F(1,2)*(1+(2+c)*b*b)**2/s**2+L**2*t**4/24/(1-t/5)
odd=L**2*t/(1-t/2)
U,H=F('.995'),F('.5')
den=4*N*(e*l)**2
z=4*F('.004')**3+12*F('1e-8')
charge=F('.49')*(8*comb(11,6)*(N*F('1e-5'))**6+4*N*176*z*z)
charge+=F('.49')*F('1.02e-6')+F('2.8e-7')/1300
def bound(d,f):
    a,h=lo/e,hi/e
    p=F('.9')*lo*(1-d)
    var=H**2*p*(1-p)/(4000*(F('.9')*e)**2)
    W=U+H*(1-a*(1-d))
    A=W**2+var
    g=lambda x:x*(U+H*(1-x))
    assert U+H>2*H*h and 0<=f<=d and A<1 and p>F(1,2)
    low=g(a*(1-d))
    high=g(h)+H*d*h*h
    loss=H*h*f*(1/(F('.9')*e)-a)
    bias=(max(1-g(a)+loss,high-1)**2+max(1-low+loss+f*h*W,g(h)-1)**2)/2
    u=cost(1,b,c)
    w=cost(1+b*b,b*(1+c),c*c+b*b)
    price=A*(2*u+w/s+2*L**2*tail+(s+F(N,400))/N+F('1.26')*(d+f))/den
    return charge+price+R**2*(bias+h*h*(var+A*(odd/N+even)/2))
for d,f in [(8,1),(20,5),(25,5),(30,5)]:
    worst=0
    for j in range(90):
        lo=e+F(j,2000)
        hi=lo+F(1,2000)
        worst=max(worst,bound(F(d,10000),F(f,10000)))
    if d<=20: assert worst<F(".000657")
    print(d,f,-(-worst*10**12//1))
