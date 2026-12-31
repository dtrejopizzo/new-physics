from fractions import Fraction as F
n=99996
eta=F(4,5)
u=1/(2-eta)
a=eta**2*u**2
b=eta**2*u
m=2*n//3
v=2048
w=F(1,v)
radius=F(1,16)
# pi^2 < 10, sqrt(2)<3/2
lower=4/(n*a/(1-3*radius/2)+20/radius**2)
upper=((1+1/(1-w))*m*b+2*v+(m*b)**2*w*w/(1-w))/(m*b)**2
assert upper<lower
assert a==F(4,9) and b==F(8,15)
for i in range(750,858):
    e=F(i,1000)
    if e>F(6,7): continue
    z=1/(2-e)
    assert z <= 3*z*z/2 and 1<=2*z*z and z*z<=4*z/3 and 2<=8*z/3
print('copies',n,'modes',2*n,'three-mode copies',m)
print('asymptotic scaled risk separate',4/a,'joint',3/b)
print('risk units 1e-9 separate lower floor',int(lower*10**9),'joint upper ceil',int(upper*10**9)+1)
print('guaranteed reduction basis points',int((1-upper/lower)*10000))
