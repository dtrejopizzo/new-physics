from fractions import Fraction as F
from math import factorial as fac,isqrt
def root(x):
    return F(isqrt(int(x*10**30))+1,10**15)
b=F(7,2);a=F(147,16);c=b*b/2;L=a+c
p=F(4,5);D=2*a*b*b
g=F(65,10**7)
N=11800
assert 2*F(22,7)*N/36+c<2070
assert 2*F(314,100)*N/36>2040
d1=b*(root(2*a*(2*N+1)/36)+c)
d2=2070*d1
print('impulse derivatives',int(d1)+1,int(d2)+1)
# Taylor on each guard, expansion at midpoint
l=F(21,25000);n=7
r=d1*(l/2)*(2070*l/2)**(n-1)/fac(n)
dr=d1*(2070*l/2)**(n-1)/fac(n-1)
mass=g+root(2*l)*r
A=n*mass/(root(l)-F(1,10**15))+root(F(2))*r
B=root(sum((2*j+1)*(j*(j+1))**2 for j in range(n))/l**3)*mass+root(F(2))*dr
print('boundary millionths',int(A*10**6)+1,int(B*10**6)+1)
tail=root(4*a*a/(9*2040**3))
guard=root(F(2))*(root(2*a)+a*root(2/a))*g
image=F(1,10**10)
# use norm of f' - L f, absorb tail via triangle
s=(root(p*D)+c*(tail*(A+L)+guard+image))/(1-c*tail)
energy=s*s+L*A*A
print('energy millionths',int(energy*10**6)+1)
h=F(35,10**6)
patch=A*root(h/3)
extra=A*A/h+2*A*(B+root(F(2))*d2*h/2)+L**2*patch*(2+patch)
k=(energy+extra)/(p*D)
eps=g+patch+F(7,10**6)
assert k*p*F(4,5)/F(83,100)<F(4,5)
ideal=F(3318174,10**8)
cap=k*ideal/(1-4*(k-1))+12*root(2*p)*eps
print('scale error and ceiling billionths',*[int(t*10**9)+1 for t in (k,eps,cap)])
assert 2*a*fac(8)/F(35*a)**8/(1-F(1,100))<image
assert c*tail<1 and F(1)<k<F(100381,100000)
assert cap<F(341181,10**7)
assert eps<F(19427,10**9)
assert F(319524,10**7)>F(93,100)*cap
assert F(532,10**8)<F(7,10**6)
print('zero defect cap billionths',int((cap-12*root(2*p)*F(7,10**6))*10**9)+1)
