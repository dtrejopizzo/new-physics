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
def low(t):
    return (1-s/3)*(t*l)**2+F(4,3)*t*l*j-C/3
G=(1-r/3)*h*h+F(4,3)*h*k-B/3
assert low(1)>h*h and eta*low(1)>h*h
assert G < 2*l*l
p=F(6,25)
q=eta-p
upper=(u+eps)*(eta*G-l*l)**2/(4*B*(G-l*l))
lower=(u-eps)*p*((eta-p)*low(1)-(1-p)*h*h)/C
assert F(1376,100000)<lower<upper<F(1379,100000)
for L in (64,96,128,160,256):
    err=eta*F(22,7)**4/(3*L**2)
    assert p*q>F(366,1000)**2
    z=(F(366,1000)-err)**2
    d=(p+err)*(q-err)-z
    t=z/(z+2*d*(1-eta+d))
    rate=(u-eps)*2*(p-err)*(1-p+err)
    rel=(u-eps)*(z*low(t)-(p+err)*(1-p-err)*h*h)/C
    if L==96:
        assert rel>F(1,100) and rate>F(17,100)
    if L==64: assert rel>F(6,1000)
from math import factorial
assert sum(F(3**i,factorial(i)) for i in range(12))>20
assert eta*F(8,3*96)*F(1,12)**4*20**30>10**32
print("relative supremum in (0.01376, 0.01379)")
print("log width 96: relative gain > 0.01, initiation > 0.17, peak rate T > 10^32")
print("log width 64: relative gain > 0.006")
