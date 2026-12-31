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
def upper(u,v):
    c0=sum(m*d*h*u*u*(F(d-1,2)+x)*(F(h-1,2)+y) for (d,h),m in zip(D,prob))
    c1=(num(u,v,1)-num(u,v,-1))/2
    c2=num(u,v,1)-c0-c1
    return sum(max(c/t**i,c/(t+e)**i) for i,c in enumerate([c0,c1,c2]))
low=root(A*p*p+B*q*q+2*p*q*t)*root(A*q*q+B*p*p+2*p*q*t)
assert F('.999')*(p*upper(p,q)+q*upper(q,p))<F('.939890')*low
rho=F('.00528')
r=F(8,17)+4*rho
assert F('.51')*(1+root(1-r*r)+e)<1
J=(1+F('.999')*(1+F(16,17)))/4-F('.999')*(25*y+16*(x-y))/34
def pd(a,b,c,f,g,h):
    assert a>0 and a*b>f*f and a*b*c+2*f*g*h>a*h*h+b*g*g+c*f*f
M=[[7449898134,1349635680,783369143,3169881393,2414512660,1027256364],
[433899478,1182097926,3252775106,715861985,-1187833587,-1960155334],
[1254332572,2854110515,4459611781,-1891800554,-2364910363,3566685812]]
n=10**10
M.append([z-sum(col) for z,col in zip([n,n,n,0,0,0],zip(*M))])
for row in M: pd(*row)
j0=((1+r)*M[0][0]+(1-r)*M[3][0])/(2*n)
assert abs(j0-J)<2*rho
L=list(map(F,['.7982536','.7316516','.939889']))
U=list(map(F,['.798254','.731652','.939890']))
for i in range(3):
    s=F(sum(row[3+i]*(d,l,d*l)[i] for row,(d,l) in zip(M,D)),n)
    assert U[i]-4*rho<s<L[i]+4*rho
a,b,c,f,g,h,u,v,w=map(F,'.7837845801 .1160853167 .1227824869 .0742131744 .1037872568 .0323558311 .1283234481 .1497765646 .0178003123'.split())
for (d,l),j in zip(D,[(1+r)/2,0,0,(1-r)/2]):
    pd(a-j,b,c,f-u*d,g-v*l,h-w*d*l)
assert min(u,v)>w>0
gap=J-2*rho+2*(sum(m*s for m,s in zip([u,v,w],L))-rho*(4*u+4*v+w))-a-b-c
assert gap>F('.0002')
print('bias .00528: unassisted overlap, assisted dual margin > .0002')
