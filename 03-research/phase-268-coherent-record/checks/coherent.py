from fractions import Fraction as F
from math import isqrt
def root(z):
    n=10**16
    q=F(isqrt(z.numerator*n*n//z.denominator),n)
    assert q*q<=z<(q+F(1,n))**2
    return q
x,y=F('.21575'),F('.172')
A,B,C=x*(1-x),y*(1-y),y-x*y
p=(16-15*F('.002'))/17
q=1-p
D=[(1,1),(1,-1),(-1,-1),(-1,1)]
prob=[1-x,0,y,x-y]
e=F(1,10**16)
t=root(A*B-C*C)
assert t>F('.06')
def num(u,v,T):
    z=0
    for (d,h),m in zip(D,prob):
        f=(d-1+2*x)/2
        g=(h-1+2*y)/2
        z+=m*d*h*(u*f+v*(B*f-C*g)/T)*(u*g+v*(A*g-C*f)/T)
    return z
# Evaluate polynomial in 1/t with interval endpoints per monomial.
def lower(u,v):
    c0=sum(m*d*h*u*u*(F(d-1,2)+x)*(F(h-1,2)+y) for (d,h),m in zip(D,prob))
    c1=(num(u,v,1)-num(u,v,-1))/2
    c2=num(u,v,1)-c0-c1
    return sum(min(c/t**i,c/(t+e)**i) for i,c in enumerate([c0,c1,c2]))
den=(root(A*p*p+B*q*q+2*p*q*(t+e))+e)*(root(A*q*q+B*p*p+2*p*q*(t+e))+e)
assert F('.999')*(p*lower(p,q)+q*lower(q,p))>F('.939889')*den
rho=F('.00516')
r=F(8,17)+4*rho
a,b,c,f,g,h,u,v,w=map(F,'.7837110724 .1166754513 .1233603412 .0741919041 .1038499784 .0324045644 .1285107370 .1499433243 .0181719541'.split())
for (d,l),j in zip(D,[(1+r)/2,0,0,(1-r)/2]):
    k=a-j
    i,o,z=f-u*d,g-v*l,h-w*d*l
    assert k>0 and k*b>i*i
    assert k*b*c+2*i*o*z>k*z*z+b*o*o+c*i*i
assert a+b+c<F('.587897')-2*rho+2*sum(t*(s-4*rho) for t,s in zip([u,v,w],map(F,['.7982536','.7316516','.939889'])))
print('K > .939889; positive dual blocks; separation at .00516')
