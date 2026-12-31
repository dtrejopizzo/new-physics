from fractions import Fraction as F
eta=F(4,5)
tau=eta*(1-F(1,10**7))
eps=F(4,10**6)
assert 6*eta*F(1,10**7)/(1-tau)<eps
m=tau**2/2
u=tau-m
def slope(w):
    return (m-eps)/(w+eps),(m+eps)/(w-eps)
l,h=slope(u)
a,b=slope(m)
# informative mass, first moment and second moment
r=tau-2*eps
s=tau+2*eps
j=2*(m-eps)
k=2*(m+eps)
B=(m-eps)*a*a+(u-eps)*l*l
C=(m+eps)*b*b+(u+eps)*h*h
assert 2*l>b and 2*a>h
def gain(L,t,high=False):
    if high:
        return (1-r/3)*(t*L)**2+F(4,3)*t*L*k-B/3
    return (1-s/3)*(t*L)**2+F(4,3)*t*L*j-C/3
from math import factorial
pi=F(314,100)
assert sum(F(35,2)**i/factorial(i) for i in range(50))>39000000
assert F(2646,1000)**2>7 and F(89,100)**2<eta
assert (F(2646,1000)+F(2030000,39000000)*F(2,5)/F(89,100))**2<2*pi*F(23,20)
def variance(v):
    val=0
    for i in range(1,101):
        h0=F(i,100)
        if h0>=1-v:break
        t=2*h0/(1-v*v+h0*h0)
        prob=F(23,20)/pi*(t+t**3/3+t**5/(5*(1-t*t)))
        if prob>=1:break
        val+=(2*i-1)*(1-prob)
    return val/10000
def cap(i):
    P,Q=F(i,1000),F(i+1,1000)
    v=max(abs(2*P/eta-1),abs(2*Q/eta-1))
    z=Q*(eta-P)-eta**2*variance(v)/4
    assert z>=0
    total=0
    for w,L,U in [(u,l,h),(m,a,b)]:
        A=gain(U,1,True)/L**2
        odd=max(0,2*z*A-2*P*(1-Q))
        even=max(0,(z*A/(1-Q))**2-P**2)
        total+=(w+eps)*U**2*(odd+even)
    return total/(2*B)
peak=max(cap(i) for i in range(800))
print('normal filtered upper ppm, rounded up:',1+peak*10**6//1)
assert peak<F(15644,10**6)
