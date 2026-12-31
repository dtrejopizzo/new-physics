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
z0=F(11,10)
assert (3*z0+z0**-4)/4<=1 and z0**150>10**6
def pair(i,j):
 a,u=tab[i]
 b,v=tab[j]
 return F(a*b),F(20*u*b+21*v*a,116)
def win(x,y):
 a,u=x
 b,v=y
 return a*b/2+V*(20*u*b+21*v*a)/116
def features(i,j):
 l=(slope[i],)*2
 r=(slope[j],)*2
 return ((win(l,tab[j])+win(tab[i],r))/2,win(l,r)/2)
feat={(i,j):features(i,j) for i,j in product(range(8),repeat=2)}
def trans(x,y):return (1+r*(-1)**(x+y))/2
def slot(x,j):
 a,b,c=j>>2,(j>>1)&1,j&1
 return trans(x,a)*trans(a,b)*trans(b,c)
P=W=G=H=0
sets={}
for i,j,k,l in product(range(8),repeat=4):
 x,y=pair(i,k),pair(j,l)
 mass=slot(i&1,j)*slot(j&1,k)*slot(k&1,l)
 for start in range(2):
  p=mass*slot(start,i)
  P+=p*x[0]/2
  W+=p*(x[0]/2+x[1])/2
  G+=p*feat[i,k][0]/2
  H+=p*feat[i,k][1]/2
  key=start,l&1,x,y
  sets[key]=sets.get(key,0)+p
print('accepted',int(50000*P),'CHSH',int(10**6*(8*W/P-4)),'win',int(10**6*W/P))
def test(z,e,wealth=False):
 def factor(pair):
  a,d=pair
  h=d*(1-2*e)**2
  if wealth:return 1-a+(a/2+h)*F(962251,10**6)+(a/2-h)*F(1147079,10**6)
  return 1-a+(a/2+h)*z+(a/2-h)*z**-4
 K=[[0,0],[0,0]]
 vals={x:factor(x) for _,_,x,y in sets}
 for (i,j,x,y),p in sets.items():K[i][j]+=p*vals[x]*vals[y]
 v=[1,1]
 for _ in range(3):v=[sum(x*y for x,y in zip(row,v)) for row in K]
 u=max(sum(x*y for x,y in zip(row,v))/a for row,a in zip(K,v))
 u=F(-(-u*10**12//1),10**12)
 if u>=1:return 1
 up=F(-(-u**250*10**14//1),10**14)
 return min(1,max(v)/min(v)*up**100*(1000 if wealth else z**-150))

W=P/2+V*(W-P/2)
print('noisy CHSH',int(10**6*(8*W/P-4)),'slope',int(10**9*G),'risk null',int(10**9*W/(50000*G**2)))
for flip in [0,e]:
 print('miss',flip,-(-test(1,flip,True)*10**12//1))
# Covariance of the quartet mean across boundaries
R=L=B=0
for i,j,k,l in product(range(8),repeat=4):
 mass=slot(i&1,j)*slot(j&1,k)*slot(k&1,l)
 g,h=feat[i,k][0],feat[j,l][0]
 for u in range(2):
  p=mass*slot(u,i)/2
  R+=p*(g+h)*(-1)**l
  L+=p*(g+h)*(-1)**u
  B+=p*g*h
coef=H+B-2*G**2+max(F(0),L*R)/(1-r**12)
risk=(2*W+max(0,coef)/100)/(50000*G**2)
print('risk upper',-(-risk*10**9//1))
assert G>0 and test(1,e,True)<F(1,20)
assert 3*27+19==4*25 and F(962251,10**6)**2*27>=25 and F(1147079,10**6)**2*19>=25
shrink=F(9,25)*risk+F(4,2500)
assert shrink<F(1,250)
print('shrink upper',-(-shrink*10**9//1))
