from fractions import Fraction as F
a,b,c,d=[F(x) for x in ('.09152574','.00479861','.00050194','.06982684')]
e,f,g,h=[F(x) for x in ('.06775205','.07321913','.01046605','.06353953')]
a,b,c,d=a*c+b*d,a*d-b*c,e*g+f*h,e*h-f*g
assert (a-c)**2+(b-d)**2<F('.00589')**2
K=100000*F('.81')/(F('.963')*F('.0257'))*(1+(F('.9')*F('.0059')/4+F('.00585')**2/4/F('.0198'))/F('.0257'))
lower=sum(1/(12+K*x*x) for x in [F('.00292'),F('.00576')])
det=a*d-b*c
u,v=(c*c+d*d)/det**2,(a*a+b*b)/det**2
assert u+v<276**2
assert ((d-b)**2+(a-c)**2)/det**2<175**2
i,j=F('.007257'),F('.009132')
assert ((d*i-b*j)**2+(a*j-c*i)**2)/det**2<F('1.5')**2
s,m=F('.925'),F('.9')
x,y=F('.034'),F('.059')
assert x*x+y*y<F('.069')**2
n,r,t=40500,12500,6500
k=s*s/(m*n)
l1=k*(u*a+v*c)
l2=k*(u*b+v*d)
assert l1*l1+l2*l2<F('.0103')**2
lin=abs(l1-2*(1-s)*x)+abs(l2-2*(1-s)*y)
eps=F('.000001')
rho=F('.0001')
gap=F('.001')
e=F('.000002')
M=F('.144')
b0=s*175+F('2.6')
Vcal=((F('.001')+eps)*b0**2/r+(F('.1')+rho)*F('2.6')**2/t)/m**2
C=k*(u*(F('.001')/m+i+e)+v*(F('.001')/m+j+e))+Vcal
C+=s*s*(u+v)*gap*F('.016')/n/m**2
R=C+(1-s)**2+x*x+y*y+lin
W=s*s*(u+v)*F('.017')/n/m**2+Vcal
D=((F('.001')+eps)/r+(F('.1')+rho)/t)/m**2
err=(gap*M+s*276*F('1.415')*e+b0*eps+F('2.6')*rho)/m
delta=(gap+eps+rho)/m
def moment(M,W,d,z):
    assert z*z>=M*M+W
    return M**4+6*M*M*W+3*W**2+4*d*W*z+d*d*W
assert 2*max(s*276/n,b0/r,F('2.6')/t)/m<F('.031')
four=moment(M,W,F('.031'),F('.25'))
tail=4*moment(0,D,F('.00035'),F('.005'))/(F('.125')-delta)**4
assert 2/t/m<F('.00035')
assert R<F('.1724')**2 and four<F('.318')**4 and D<F('.0044')**2
upper=(F('.1724')+err)**2+F('2.5')*(delta*(F('.1724')+err)**2+F('.0044')*(F('.318')+err)**2)+tail
for name,value in [('R',R),('W',W),('four',four),('err',err),('upper',upper)]:
    print(name,value*10**6//1)
assert upper<F('.0315')<F('.0317')<lower
assert F('.075')*F('.0065')<F('.0005')
print('shifted below 0.0315, adaptive resonance above 0.0317')
