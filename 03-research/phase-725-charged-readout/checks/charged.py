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
C=k*(u*(F('.001')/m+i+F('.000002'))+v*(F('.001')/m+j+F('.000002')))
C+=F('.001')*(s*175+F('2.6'))**2/r/m**2+F('.1')*F('2.6')**2/t/m**2
err=F('.0008')
assert err**2>2*276**2*F('.000002')**2*s*s
R=C+(1-s)**2+x*x+y*y+lin+2*err*F('.144')+err**2
V=C+F('.0103')
assert s*276/m/n<F('.016') and (s*175+F('2.6'))/m/r<F('.016') and F('2.6')/m/t<F('.016')
D=(F('.001')/r+F('.1')/t)/m**2
M=F('.145')
fourth=M**4+6*M**2*V+4*M*F('.016')*V+3*V**2+F('.016')**2*V
assert fourth<F('.09')**2
assert D<F('.0044')**2
tail=4*(3*D**2+(1/m/t)**2*D)*8**4
upper=R+F('2.5')*F('.0044')*F('.09')+tail
for name,z in [('lower',lower),('numerator',R),('upper',upper)]:
    print(name,'in millionths',z*10**6//1,z*10**6//1+1)
assert lower>F('.0317') and upper<F('.0317')
