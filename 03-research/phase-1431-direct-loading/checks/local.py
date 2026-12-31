from fractions import Fraction as F
from math import isqrt
J,q,H,k2=F(32413,181600),F(211,1600),F(900,271),F(34384,51529)
s,v,e=F(199,200),F(49,50),F(1,10000)
for D in (64,):
 c=[min(i+1,D-i) for i in range(D)]
 Z=sum(t*t for t in c)
 M=F(sum(t*t*(D-1-2*i)**2 for i,t in enumerate(c)),Z)+e*(D-1)**2
b,a=2000,F(1,98)
z=1-F(b,500000)
U,W=[sum(c[i]*c[i+h]*z**bin(i^(i+h)).count("1") for i in range(D-h))/Z for h in (1,2)]
def weights(t):
 return ((1-t)**2/8,(1-t*t)/8,(1+t)**2/8)
t=F(9,10)
P,A,B=weights(t)
C=(B+3*A)/4
d=(B-A)/4
T=2*A+B-3*d*d/(2*C)
l=d/T
m=1-3*d*l/(2*C)
assert 3*l*l+m*m==k2
from itertools import product
from math import factorial
S=10**18
def box(x,y=None):
 if y is None:y=x
 return int(x*S//1),int(-(-y*S//1))
def add(*args):return sum(x[0] for x in args),sum(x[1] for x in args)
def neg(x):return -x[1],-x[0]
def mul(x,y):
 p,q=x;r,t=y
 h=p*r,p*t,q*r,q*t
 return min(h)//S,-(-max(h)//S)
def cm(x,y):
 p,q=x;r,t=y
 return add(mul(p,r),neg(mul(q,t))),add(mul(p,t),mul(q,r))
def mm(x,y):
 def entry(i,j):
  u,w=cm(x[2*i],y[j]),cm(x[2*i+1],y[2+j])
  return add(u[0],w[0]),add(u[1],w[1])
 return [entry(i,j) for i,j in product(range(2),repeat=2)]
def power(x,n):
 if n==1:return x
 u=power(x,n//2)
 v=mm(u,u)
 return mm(v,x) if n%2 else v
amp=F(99,100)
eta=amp**2
gamma=amp*F(199,200)
loss=1-eta
# index -> (second moment, slope, squared eigenvalue, drift numerator)
za=3*l*l/2
assert e==F(1,10000) and s==F(199,200)
for pct,xx,yy in [(99,344,338),(98,341,335),(97,337,332),(96,333,327),(95,329,323)]:
 T=F(pct,100)
 h=T*eta
 data={0:[(T,T,1,0)],4:[(T*T*za,0,k2,T*T*za),(T*(1-T),0,1,0)]}
 for i,w,sign in [(2,F(1,4),1),(1,F(3,4),-1)]:
  bright=(3*l*l*(1-w)+sign*3*l*m*gamma/2+m*m*w*eta)/2
  dark=k2*w*eta/2
  d=sign*3*l*gamma/4+m*w*eta
  x=T*(1-h)*w
  data[i]=[(T*T*(bright+dark),T*T*d,k2,T*T*(bright-dark)),(x+T*(1-T)*(1-w),x,1,0)]
 for i,prob in [(6,F(1,8)),(5,F(3,8)),(3,F(1,2))]:
  z0=prob*3*l*l*T*T*(1-h)
  y=prob*T*h*(1-T)
  data[i]=[(z0+(m*m+k2)*y,0,k2,z0+(m*m-k2)*y),(2*prob*T*(1-T)*(1-h),0,1,0)]
 for items in data.values():
  assert sum(row[1] for row in items)<=1
  assert all(0<=d and abs(z)<=V for V,d,K,z in items)
  assert sum(z!=0 for V,d,K,z in items)<=1
 def kernel(t,h):
  r=box(-t-F(1,4000),-t)
  mat=[]
  for i,j in product(range(2),repeat=2):
   real=imag=box(0)
   for u,w,y in product(range(2),repeat=3):
    idx=4*u+2*w+y
    if idx not in data:continue
    def tr(p,q):return add(box(1),r if p==q else neg(r))
    prob=mul(box(F((-1)**(u*i+y*j),8)),mul(tr(u,w),tr(w,y)))
    for V,R,K,_ in data[idx]:
     arg=h*a
     def coeff(n):
      return sum((-K)**k*arg**(2*k+n)/factorial(2*k+n) for k in range(5))
     def pad(x):return add(box(x),(-1,1))
     real=add(real,mul(prob,pad(-V*coeff(2))))
     imag=add(imag,mul(prob,pad(R*coeff(1))))
   if j:real,imag=mul(real,r),mul(imag,r)
   if i==j:real=add(real,mul(r,mul(r,r)) if i else box(1))
   mat.append((real,imag))
  return mat
 def att(h):
  z0=1-F(b,500000)
  z1=z0+(1-z0)**2/2
  def val(z):return sum(c[i]*c[i+h]*z**bin(i^(i+h)).count("1") for i in range(D-h))/Z
  return box(val(z0),val(z1))
 A1,A2=att(1),att(2)
 def mag(x):return F(max(map(abs,x)),S)
 def point(x,kernels):
  u,w=[power([(p,mul(box(x),q)) for p,q in mat],b) for mat in kernels]
  mu=mul(A1,u[0][1])
  second=(1-F(mul(A2,w[0][0])[0],S))/2+2*e
  var=second-max(0,F(mu[0],S)-4*e)**2+(1-s)*(mag(mu)+4*e)**2
  cross=(mag(u[1][1])+4*e)*(mag(u[2][1])+4*e)
  return mu,var+3*cross
 step=F(1,1000)
 rows=[]
 for j in range(80):
  ks=[kernel(F(3560+j,4000),h) for h in (1,2)]
  rows.append([point(i*step,ks) for i in range(101)])
 def test(scale):
  worst=0
  for i in range(100):
   for row in rows:
    bias=max(mag(add(mul(row[k][0],box(s,1)),neg(box(scale*k*step)))) for k in (i,i+1))+4*e+16*step**2/8
    var=max(row[k][1] for k in (i,i+1))+320*step**2/8
    worst=max(worst,(bias**2+var/47)/scale**2)
   if (i+1)%5==0:yield -(-worst*10**9//1)
 M0=M-e*(D-1)**2
 M4=F(sum(t*t*(D-1-2*i)**4 for i,t in enumerate(c)),Z)+e*(D-1)**4
 def limits(K):
  return 1-K*a*a*M/2,1-K*a*a*(M0-e*(D-1)**2)/2+K*K*a**4*M4/24
 def probs(t):
  P,A,B=weights(t)
  return [P,A,B,A,A,B,A,P]
 def cell(t):
  ends=list(zip(probs(t),probs(t+F(1,10000))))
  L=U=V=R=drift=0
  signs=[0,0]
  for idx,items in data.items():
   low,high=min(ends[idx]),max(ends[idx])
   for w,d,K,dr in items:
    V+=high*w
    R+=high*d
    L+=low*d*limits(K)[0]
    U+=high*d*limits(K)[1]
    drift+=high*dr**2
    signs[idx%2]+=(high if idx%2 else low)*d
  assert 3*signs[0]/4>signs[1] and R<F(19,100)
  H=(t+F(1,10000))/(1-(t+F(1,10000))**3)
  noise=b*(V+2*H*v*v*M*a*a*drift)
  mix=(v*b*R)**2*(1-s+a**4*M4/4)
  return s*b*v*L,b*v*U,noise,mix
 assert a*a*((b*F(19,100))**2+9*b*F(19,100))<16
 cells=[cell(F(i,10000)) for i in range(8900,9100)]
 def risk(c):
  return max((noise/47+(mix/47+max(abs(c-L),abs(c-U))**2)/100)/c**2 for L,U,noise,mix in cells)
 def response(t):
  weights=probs(t)
  R=V=right=0
  for idx,items in data.items():
   for w,d,K,_ in items:
    R+=weights[idx]*d
    V+=weights[idx]*w
    right+=(-1)**(idx%2)*weights[idx]*d
  return v*R,V,right
 def controls(i):
     x,y,z=[response(F(j,100))[i] for j in [89,90,91]]
     return x,2*y-(x+z)/2,z
 assert min(controls(2))>0
 assert s==F(199,200) and e==F(1,10000)
 G=response(F(9,10))[0]
 gainerr=max(abs(a/G-1) for a in controls(0))
 q=max(controls(1))/(2936*G**2)
 d=F(13,100)
 smax=d*(1+gainerr)
 bias=gainerr*d+gainerr*(2+gainerr)*d*d/2+d**4/8
 var=q/2+(2*smax*smax*q+q*q)/4
 def floor(T):
  P,A,B=weights(F(9,10))
  J=T*P
  for mass,w in [(B,F(1,4)),(A,F(3,4))]:
   a,b=1-w+gamma**2*w,gamma**2*w
   J+=mass*T*(2*a*b/(a+b)+(1-gamma**2)*w)
  return 4/(101000*J*F(397,396)+2400)-F(1,25*10**8)
 for x,y in [(F(i,100),j) for i,j in [(xx,yy)]]:
  X=list(test(x))[-1]
  Y=-(-risk(y)*10**9//1)
  base=F(X+Y,10**9)
  root=F(isqrt((base*10**18)//1)+1,10**9)
  upper=(root+bias/10)**2+var/100+(F(91,100)**193+F(1,10**8))/25
  print(T,x,y,X,Y,-(-upper*10**9//1),floor(F(1))*10**9//1,floor(T)*10**9//1)
