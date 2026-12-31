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
data={0:(1,1,1),4:(3*l*l/2,0,k2),
 2:(((3*l+m)**2+k2)/8,(m+3*l)/4,k2),
 1:((3*(m-l)**2+3*k2)/8,3*(m-l)/4,k2)}
assert sum(p*data[i][0] for i,p in enumerate([P,A,B,0,A]) if p)==J
def kernel(t,h):
 r=box(-t-F(1,2000),-t)
 mat=[]
 for i,j in product(range(2),repeat=2):
  real=imag=box(0)
  for u,w,y in product(range(2),repeat=3):
   idx=4*u+2*w+y
   if idx not in data:continue
   V,R,K=data[idx]
   def tr(p,q):return add(box(1),r if p==q else neg(r))
   prob=mul(box(F((-1)**(u*i+y*j),8)),mul(tr(u,w),tr(w,y)))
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
step=F(1,500)
rows=[]
for j in range(40):
 ks=[kernel(F(1780+j,2000),h) for h in (1,2)]
 rows.append([point(i*step,ks) for i in range(76)])
def test(scale):
 worst=0
 for i in range(75):
  for row in rows:
   bias=max(mag(add(mul(row[k][0],box(s,1)),neg(box(scale*k*step)))) for k in (i,i+1))+4*e+16*step**2/8
   var=max(row[k][1] for k in (i,i+1))+320*step**2/8
   worst=max(worst,(bias**2+var/50)/scale**2)
  if (i+1)%5==0:yield -(-worst*10**9//1)
P,A,B=weights(F(91,100))
Q=P+(B+3*A)/4
for i,opts in enumerate(zip(*(test(F(j,100)) for j in range(330,355)))):
 f=(i+1)*5*step
 print(f,min(opts),330+opts.index(min(opts)),10**9//(101000*Q*(1+f*f/(3*(1-f*f)))+F(484,49)/f**2))
rl=weights(F(89,100))
R=rl[0]+3*(B-rl[1])*l/4+(B+3*rl[1])*m/4
assert m>l and R<F(19,100)
assert a*a*((b*R)**2+9*b*R)<16
assert list(test(F(7,2)))[9]<10**9//(101000*Q*(1+F(1,297))+F(48400,49))
