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
delta=(4*k*k-2*r*B)/(6*B)
assert eta**2*delta<F(1571,10000)
assert eta**2+(1-eta)**2<(F(5,8)+1-eta)**2
assert F(32,100)/(F(32,100)+4*(eta*(1-eta)*F(2,5))**2)<F(953,1000)
x=F(3,20)
z=eta**2*x*(1-x)
W=2*z+4*(eta*(1-eta)*x)**2
H=2*eta*x*(1-eta*x)
t=2*z/W
assert 2*t*l>b
total=0
for w,L,U in [(u,l,h),(m,a,b)]:
    assert F(5,8)*(gain(U,1,True)/L**2-F(2,3)*F(47,1000))<1
    net=W*gain(L,t)-H*U**2
    assert net>0
    total+=(w-eps)*net/(2*C)
print('normal parity ceiling < 15.71 percent')
print('paired even trigger strictly adverse in interior')
print('paired odd relative lower bound in ppm:',total*10**6//1)
