from fractions import Fraction as F
from itertools import product
eta=F(9801,10000)
gamma=F(98505,100000)
r=F(-9,10)
# acceptance and unnormalized polarization
tab=[(0,0),((1+3*eta)/8,(1-3*eta)/16-3*gamma/8),
 ((3+eta)/8,(3-eta)/16+3*gamma/8),((1-eta)/2,(1-eta)/4),
 (F(1,2),F(1,4)),(3*(1-eta)/8,3*(1-eta)/16),((1-eta)/8,(1-eta)/16),(0,0)]
e=F(1,100)
V=(1-2*e)**2
sn,cs=F(444,1405),F(1333,1405)
assert sn*sn+cs*cs==1
slope=[F(0)]*8
tab=[(F(a),F(m)) for a,m in tab]
for i,(a,m) in enumerate(tab):
 w={1:F(3,4),2:F(1,4)}.get(i,0)
 shift=sn**2*(eta*w/2-(a+m)/2)
 tab[i]=(a+shift,m+shift)
 if w:slope[i]=2*cs*sn*((-1 if i==1 else 1)*3*gamma/16+eta*w/4)
n=100000
def tr(i,j):return (1+r*(-1)**(i+j))/2
def slot(i):return tr(i>>2,(i>>1)&1)*tr((i>>1)&1,i&1)/2
p=sum(slot(i)*tab[i][0] for i in range(8))
g=sum(slot(i)*slope[i]/2 for i in range(8))
L=sum(slot(i)*(-1)**(i>>2)*slope[i]/2 for i in range(8))
R=sum(slot(i)*(-1)**i*slope[i]/2 for i in range(8))
risk=(p*(1-p)+2*abs(L*R)*abs(r)/(100*(1-abs(r)**3)))/(n*g**2)
print('mean and slope',p,g)
print('herald risk upper',-(-risk*10**9//1))
def y(i):
 if i==1:return 2*sn*(gamma/16+3*eta/16)
 if i==2:return 2*sn*(-gamma/16+eta/16)
 return F(0)
P=A=B=0
for i,j in product(range(8),repeat=2):
 prob=slot(i)*slot(j)*(1+(-1)**(i+(j>>2))*r**4)
 P+=prob*tab[i][0]*tab[j][0]
 A+=prob*y(i)*tab[j][0]
 B+=prob*tab[i][0]*y(j)
gain=3*(n//2)*V*(A*A/4+F(200,841)*B*B)/P
print('joint pass, signal coefficients without sqrt3',P,A,B)
print('increment floor millionths',int(10**6*gain))
def win(t,u):
 return t[0]*u[0]/2+V*(20*t[1]*u[0]+21*t[0]*u[1])/116
W=G=0
for i,j in product(range(8),repeat=2):
 prob=slot(i)*slot(j)*(1+(-1)**(i+(j>>2))*r**4)
 W+=prob*win(tab[i],tab[j])
 G+=prob*(win((slope[i],)*2,tab[j])+win(tab[i],(slope[j],)*2))/2
null=2*W/(n//2*G*G)
print('unbiased and shrunk win null floors',int(10**9*null),int(10**9*null*F(9,25)))
print('herald information floor',int(n*2*g*g/(p*(1-p))))
assert gain>F(77,100) and risk<null*F(9,25)
