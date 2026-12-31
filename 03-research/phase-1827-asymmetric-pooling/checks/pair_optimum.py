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
for branches in [[(u,l,h)],[(m,a,b)],[(u,l,h),(m,a,b)]]:
    A=sum((w+eps)*gain(y,1,True) for w,x,y in branches)
    D=sum((w-eps)*x*x for w,x,y in branches)
    assert eta*A>D
    up=(eta*A-D)**2/(4*B*(A-D))
    cap=F(14,1000) if len(branches)==1 else F(1891,100000)
    assert up<cap
p=F(1,5)
def net(z,t,cap):
    return sum((w-eps)*z*gain(x,t)-(w+eps)*cap*y*y for w,x,y in [(u,l,h),(m,a,b)])/C
assert net(p*(eta-p),1,p*(1-p))>F(1885,100000)
for width in (96,128,192):
    err=eta*F(22,7)**4/(3*width**2)
    z=(F(3464,10000)-err)**2
    assert F(3464,10000)**2<p*(eta-p)
    d=(p+err)*(eta-p-err)-z
    t=z/(z+2*d*(1-eta+d))
    assert 2*t*l>b
    assert gain(l,t)>0 and gain(a,t)>0
    assert net(z,t,(p+err)*(1-p-err))>{96:F(11,1000),128:F(14,1000),192:F(169,10000)}[width]
assert eta**2/2*((1-2*r/3)*C+F(4,3)*k*k-B)/(2*B)<F(786,10000)
print('one branch < 1.4 percent, both branches supremum in (1.885,1.891) percent')
print('finite width 96,128,192: relative gain above 1.1,1.4,1.69 percent')
print('all charge-preserving local strategies: relative gain below 7.86 percent')
