from fractions import Fraction as F
from math import comb
from functools import lru_cache
class I:
 def __init__(s,l,r=None):
  s.l,s.r=(l.l,l.r) if isinstance(l,I) else (F(l),F(l if r is None else r))
 def __add__(s,t):
  t=I(t);return I(s.l+t.l,s.r+t.r)
 __radd__=__add__
 def __mul__(s,t):
  t=I(t);a=[x*y for x in (s.l,s.r) for y in (t.l,t.r)]
  return I(min(a),max(a))
 __rmul__=__mul__
 def mag(s):return max(abs(s.l),abs(s.r))
def sym(x):return I(-x,x)
n,m=43000,47000
P,Q,b,L,q=map(F,['.060725','.060179','.03495','.8','.46'])
var=P-(b*L)**2
adj=var-2*q*b*L*(1-P)+q*q*P*(1-P)
VN=10**6*(P/n+adj/m)
VW=10**6*var/(m*L*L)
low=10**6*(Q-F('.0354')**2-F('.00735')**2)/(m*L*L)
C=10**6*(F('.0147')*(F('.071')+q)+F('.00036')*(1+q))/(2*m*L)
# one pilot centered summand, both coordinates
M=F('.034')
V=F('.00005')
K={2:V}
for j in range(3,9):
 K[j]=V*M**(j-2)+sum(comb(j-1,l-1)*K[l]*V*M**(j-l-2) for l in range(2,j-1))
def cumul(i,j):
 if i+j>2:return sym(m*K[i+j])
 return [I(low,VW),sym(C),I(0,VN)][i]
@lru_cache(None)
def moment(i,j):
 if i+j<2:return I(int(i+j==0))
 return sum((comb(i-int(i>0),s-int(i>0))*comb(j-int(i==0),t-int(i==0))*cumul(s,t)*moment(i-s,j-t)
             for s in range(int(i>0),i+1) for t in range(int(i==0),j+1) if s+t>=2),I(0))
def prod(A,B,i):
 return sum(x*y*moment(i,j+l) for j,x in enumerate(A) for l,y in enumerate(B))
def bound(t):
 a,h,j,k=map(F,['28.02','-.135','-.0895','.005'])
 G=[a+t*(h+t*(j+t*k)),h+t*(2*j+3*k*t),j+3*k*t,k]
 B=F('.03513')+t*F(1,1000)
 H=[B*x for x in G]
 H[0]=H[0]+(-1)
 main=prod(G,G,2).r+700*prod(G,H,1).mag()+350**2*prod(H,H,0).r
 e=F('.0828')
 return main+e**2*prod(G,G,0).r+2*e*(prod(G,G,1).mag()+350*prod(G,H,0).mag())
assert 1000*(1+q+F('.071')+q*P)/m<M
assert 1000*(1+F('.071'))/(m*L)<M
assert max(P*(1+q*q),P/(L*L))*10**6/m**2<V
def cover(l,r):
 global count
 count+=1
 u=bound(I(l,r))
 if r-l<=F(1,64):return u
 mid=(l+r)/2
 return max(cover(l,mid),cover(mid,r))
count=0
U=max(cover(F(j,5),F(j+1,5)) for j in range(-1,46))/10**6
print('upper billionths',int(U*10**9)+1)
g=F('.000365')
assert F('.00000532')+F('.895')*F('.0004')<g
assert F('.895')**2>F('.8')
assert (F('.6')+g)*g<F('.00022')
assert F('.03513')-F('.8')*F('.00022')>b
assert F('.044008')+F('.00022')<F('.04423')
assert F('.04423')*L<F('.0354')
assert 2*F('.04423')*F('.16')+2*F('.00022')<F('.0147')
assert 2*F('.00022')*L*L<F('.00036')
assert F('1.415')*(g+F('2.24')*g*g)+F('1.415')*F('3.24')*g*g<F('.00052')
assert F('2.24')**2>5 and F('1.415')**2>2
assert U<F('.002078762')
from fractions import Fraction as F
from math import factorial
T=F('.01')
E=1/sum(F(5)**j/factorial(j) for j in range(40))
r=4*(12*T*T*E+576*T**3*E)
angle=F('1.5')*r/(F('.111')-r)
cost=F('.8')*(F(88,7)*T*T/F('2.44')+r/2)
m=cost+4*angle
k=(F('.8')*(F('.1111')+r))**2/4
I0=4*k/(F('.36348')-m)
curv=k/(k+(F('.01361')-m)*(F('.6228')-m))
assert m<F('.01361') and 0<curv<1
from math import isqrt
def up(x):
 return F(isqrt(int(x*10**24))+1,10**12)
def budget(y):
 return (up(I0/(1-curv*y*y))+2*F('.00052')/(1-y))**2
R=F('.35')
def mass(t):return F(15,8)*(t-2*t**3/3+t**5/5)
for j in (386,):
 v=F(j,1000)
 J=10/R**2
 for i in range(100):
  s=R*F(i+1,100)
  J+=100000*(mass(F(i+1,100))-mass(F(i,100)))*max((F('.8')-v)**2*budget((F('.8')-v)*s),v*v*budget(F('.64')+v*s))
 print(j,int(10**9/J))
assert budget(0)>F('.019')
assert 1/J>F('.002147799') and 1-U*J>F('.032')
