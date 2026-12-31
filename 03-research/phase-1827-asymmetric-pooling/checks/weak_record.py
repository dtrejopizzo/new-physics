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
# Balanced sharp sea, real log rows, JP Taylor bound
def receipt(width,keep,delta):
    err=eta*F(22,7)**4/(3*width**2)
    z=(eta/2-err)**2
    d=eta**2/4-z
    H=eta*(1-eta/2)
    t=z/(z+2*d*(1-eta+d))
    R=2*z*keep/H
    total=0
    for w,L,U in [(u,l,h),(m,a,b)]:
        extra=j*t*L*delta+(t*t*L*L*delta**2-C*(1-t*t*(1-delta**2)))/2
        assert extra>0
        net=R*extra-U**2*delta**2
        assert net>0
        total+=H*(w-eps)*net/(2*C)
    print('width',width,'delivery switch',keep,'lower ppm',total*10**6//1)
    return total
print('relative trace above local')
assert receipt(192,F(1),F(1,3))>F(1567,100000)
assert receipt(512,F(1,4),F(1,16))>F(989,10**6)
