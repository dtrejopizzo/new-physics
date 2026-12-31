from fractions import Fraction as F
from math import comb,factorial
eta=F(999,1000)
def params(t,x,h):
 d=eta-t-x
 k=t*d
 b=k/2+h*(t+d+h)
 c=1-t-d-2*h+b
 p=1-b-c
 return d,k,b,c,p
def ceiling(t,x,h,F0,F1):
 d,k,b,c,p=params(t,x,h)
 f=k*k*(1/b+1/c)/4+(t+k)**2/(2*(p+d))+(t-k)**2/(2*(p-d))
 u=t*t/p
 v=t**4*(1/(p*p+d*d)+1/(p*p-d*d))/2
 l=k*k*(1/b+1/c)/4
 g=(t+k)**2/(2*(p+d))+(t-k)**2/(2*(p-d))
 return max((F0*(l*l+2*l*g+2*l*u)+F1*(g*g+2*g*u+v)).h,
            (F0*2*l*u+F1*(2*g*u+2*v)).h,(F1*4*v).h)/2
def rows(t,x,h):
 d,k,b,c,p=params(t,x,h)
 m=[b,c,p]
 w=[-k/2,-k/2,k]
 return [(m[i]*m[j],w[i]*w[j],0) for i in range(3) for j in range(3) if i+j<4]+[((p*p+3*d*d)/4,(k*k+t*t)/4,0),((p*p-d*d)/4,(k*k-t*t)/4,0)]+[((p*p-d*d)/4,k*k/4,t*t/4)]*2
from math import isqrt
class I:
 def __init__(self,l,h=None):
  self.l,self.h=l,l if h is None else h
 def __add__(self,b):
  b=box(b)
  return I(self.l+b.l,self.h+b.h)
 __radd__=__add__
 def __neg__(self):return I(-self.h,-self.l)
 def __sub__(self,b):return self+-b
 def __rsub__(self,b):return -self+b
 def __mul__(self,b):
  b=box(b)
  z=[i*j for i in (self.l,self.h) for j in (b.l,b.h)]
  return I(min(z),max(z))
 __rmul__=__mul__
 def __truediv__(self,b):
  b=box(b)
  assert b.l>0
  return self*I(F(1)/b.h,F(1)/b.l)
 def __rtruediv__(self,b):return box(b)/self
 def __pow__(self,n):
  if n==4:return (self*self)*(self*self)
  assert n==2
  return self*self
def box(x):return x if isinstance(x,I) else I(x)
T=F(8,100)
nom=rows(T,0,0)
G=sum((a*a+b*b)/p for p,a,b in nom)
S=[F(1,200)]*2
risk=0
varmax=0
# bound coarse residual angle via two oriented half-planes
a0=F(795,10000)
v0=F(807,10000)
# tail beyond pi/2, Bernstein exponent and positive exponential series
def expneg(x):
 return 1/sum(x**j/factorial(j) for j in range(32))
# E residual moments via sin(angle)>=2 angle/pi on [0,pi/2]
rate=1700*a0**2*F(7,11)**2/(2*(v0+F(10,9)*a0/3))
def momentBound(j):
 return 2*factorial(j)/rate**j+F(22,7)**(2*j)*expneg(rate*F(3,2)**2)
phase=v0/(11000*T*T)+momentBound(3)/18+2*F(1,160)**2*momentBound(1)

for i in range(-20,20):
 t=I(T+F(i,40000),T+F(i+1,40000))
 for j in range(10):
  x=I(F(j,100000),F(j+1,100000))
  h=I(F(0),x.h)
  out=rows(t,x,h)
  V=L=H=0
  for idx,((p,a,b),(q,c,e)) in enumerate(zip(nom,out)):
   assert q.l>0
   V+=q*((a*a+b*b)/(p*p))
   L+=(a*c+b*e)/p

  a=L/G*F(988,1000)
  bias=max(abs(a.l-1),abs(a.h-1))
  risk=max(risk,16*F(988,1000)**2*V.h/(85600*G**2)+2*(bias**2+a.h*phase))
  if i==-20:
   for n,(a,b) in enumerate(((1046,1102),(1097,1252))):
    for norm2,bound in [(F(1,2),a),(1,b)]:
     A=F(3,2)*(2-F(3,2)*n*F(16,25))
     assert (2/F(bound,1000)-1)**2<=1-norm2/A
    S[n]=max(S[n],ceiling(t,x,h,F(a,1000),F(b,1000)))
R=F(4,5)
a=5
c=F(3,2)
beta=F(25,100)
def avg(n,k=0):
 return R**n*(a+1)*(a+2)*sum((-1)**i*comb(a-k,i)*F(2,4+n+2*i) for i in range(a-k+1))
assert avg(0)==1
# F secant in radius squared
J=S[0]+(S[1]-S[0])*avg(2)/R**2
b=5*c
d=2*a/R**2
cost=b*b*avg(2)+2*b*d*(avg(2,1)-c*avg(4,1))+d*d*(avg(2,2)-2*c*avg(4,2)+c*c*avg(6,2))
cost+=beta**2+2*beta*(b*avg(1)+d*(avg(1,1)-c*avg(3,1)))
lower=(4-c*avg(2)+beta*avg(1))**2/(100000*J+cost)
print('risk, S, prior cost, lower',risk*10**7//1+1,[z*10**7//1+1 for z in S],cost*100//1+1,lower*10**7//1)
assert beta**2*F(795,10000)<=min(S)
assert risk<F(2382,100000) and lower>F(2436,100000)
assert 3400+11000+85600==100000
unpaid=(4-c*avg(2))**2/(100000*J+cost-beta**2-2*beta*(b*avg(1)+d*(avg(1,1)-c*avg(3,1))))
print('zero phase column lower millionths',unpaid*10**6//1)
